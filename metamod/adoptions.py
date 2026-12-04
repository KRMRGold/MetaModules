"""Compare recorded guidance adoptions against a local committed branch."""

import os
import re
import subprocess
from pathlib import Path, PurePosixPath

import yaml

from scripts.validate_repository import ALLOWED_TYPES, ROOT, SEMVER_RE, parse_front_matter

REPOSITORY_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+")
GUIDANCE_DIRS = {"modules", "workflows", "architecture", "instruction-kits"}
POLICIES = {"follow-current", "pinned", "local-adaptation"}
COMMIT_RE = re.compile(r"[0-9a-fA-F]{40}(?:[0-9a-fA-F]{24})?")


class AdoptionLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise ValueError(f"Duplicate YAML key in the mapping on line {node.start_mark.line + 1}")
        return mapping


def mapping(value, location):
    if not isinstance(value, dict):
        raise ValueError(f"{location} must be a mapping")
    return value


def text_field(data, key, location):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or re.search(r"[\x00-\x1f\x7f]", value):
        raise ValueError(f"{location}.{key} must be a non-empty single-line string")
    return value


def revision(data, key, location):
    field = f"{location}.{key}"
    entry = mapping(data.get(key), field)
    version = text_field(entry, "version", field)
    commit = text_field(entry, "commit", field)
    if not SEMVER_RE.fullmatch(version):
        raise ValueError(f"{field}.version must use MAJOR.MINOR.PATCH")
    if not COMMIT_RE.fullmatch(commit):
        raise ValueError(f"{field}.commit must be a full Git commit SHA")
    return {"version": version, "commit": commit.lower()}


def load_adoptions(path: Path):
    try:
        document = yaml.load(path.read_text(encoding="utf-8-sig"), Loader=AdoptionLoader)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid adoption YAML in {path}: {exc}") from exc
    record = mapping(document, "Adoption record")
    if record.get("schema_version") != "1":
        raise ValueError('Adoption record schema_version must be "1"')
    project = text_field(record, "project", "Adoption record")
    source = mapping(record.get("guidance_source"), "guidance_source")
    repository = text_field(source, "repository", "guidance_source")
    if not REPOSITORY_RE.fullmatch(repository) or repository.split("/")[1] in {".", ".."}:
        raise ValueError("guidance_source.repository must be an owner/repository identifier")
    branch = text_field(source, "canonical_branch", "guidance_source")
    entries = record.get("adoptions")
    if not isinstance(entries, list):
        raise ValueError("adoptions must be a list")

    selected = []
    seen = set()
    for index, raw in enumerate(entries, start=1):
        location = f"Adoption {index}"
        entry = mapping(raw, location)
        name = text_field(entry, "name", location)
        kind = text_field(entry, "type", location)
        policy = text_field(entry, "update_policy", location)
        if kind not in ALLOWED_TYPES:
            raise ValueError(f"{location}.type is unsupported: {kind!r}")
        if policy not in POLICIES:
            raise ValueError(f"{location}.update_policy is unsupported: {policy!r}")

        source = mapping(entry.get("source"), f"{location}.source")
        if "repository" in source:
            source_repo = text_field(source, "repository", f"{location}.source")
            if source_repo.casefold() != repository.casefold():
                raise ValueError(f"{location}.source.repository must match guidance_source.repository; reconcile historical aliases explicitly")
        source_path = text_field(source, "path", f"{location}.source")
        posix = PurePosixPath(source_path)
        if (
            len(posix.parts) < 2
            or posix.parts[0] not in GUIDANCE_DIRS
            or posix.as_posix() != source_path
            or ".." in posix.parts
            or posix.suffix != ".md"
            or re.search(r"[\\:]", source_path)
        ):
            raise ValueError(f"{location}.source.path must be a repository-relative guidance Markdown path")
        if source_path in seen:
            raise ValueError(f"Guidance path appears more than once: {source_path}")
        seen.add(source_path)

        revision(entry, "initial_adoption", location)
        effective = revision(entry, "effective_revision", location)
        deviations = entry.get("deviations", [])
        if not isinstance(deviations, list) or any(
            not isinstance(item, str) or not item.strip() for item in deviations
        ):
            raise ValueError(f"{location}.deviations must be a list of non-empty strings")
        selected.append({
            "name": name,
            "path": source_path,
            "type": kind,
            "update_policy": policy,
            "effective_revision": effective,
            "deviations": deviations,
        })
    return project, repository, branch, selected


def git_read(root: Path, *args):
    return subprocess.run(
        ["git", *args],
        cwd=root,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1"},
        capture_output=True,
    )


def source_at(root, commit, path, label):
    result = git_read(root, "cat-file", "blob", f"{commit}:{path}")
    if result.returncode:
        raise ValueError(f"{label} has no readable file at {commit}:{path}")
    try:
        metadata, error = parse_front_matter(result.stdout.decode("utf-8"))
    except UnicodeDecodeError as exc:
        raise ValueError(f"{label} is not UTF-8") from exc
    if error:
        raise ValueError(f"{label}: {error}")
    version = metadata.get("version")
    kind = metadata.get("type")
    if not isinstance(version, str) or not SEMVER_RE.fullmatch(version):
        raise ValueError(f"{label} lacks a valid MAJOR.MINOR.PATCH version")
    if not isinstance(kind, str) or kind not in ALLOWED_TYPES:
        raise ValueError(f"{label} lacks a supported guidance type")
    return result.stdout, {"commit": commit, "version": version, "type": kind, "id": metadata.get("id", PurePosixPath(path).stem), "path": path}


def source_diff(root, effective, canonical, path, current_path=None):
    result = git_read(
        root,
        "--literal-pathspecs", "diff",
        "--no-ext-diff", "--no-textconv", "--no-color", "--no-renames",
        "--no-relative", "--text", "--unified=3",
        effective, canonical, "--", path, current_path or path,
    )
    if result.returncode or not result.stdout:
        raise ValueError("Could not generate a diff between the verified source revisions")
    return result.stdout.decode("utf-8")


def current_source(root, commit, identifier):
    listing = git_read(root, "ls-tree", "-r", "-z", "--name-only", commit, "--", *sorted(GUIDANCE_DIRS))
    if listing.returncode:
        raise ValueError("Cannot enumerate canonical guidance")
    matches = []
    for raw in listing.stdout.split(b"\x00"):
        path = raw.decode("utf-8")
        if not path.endswith(".md"):
            continue
        content, metadata = source_at(root, commit, path, "Canonical revision")
        if metadata["id"] == identifier:
            matches.append((content, metadata))
    if len(matches) != 1:
        raise ValueError(f"Canonical revision has no readable file for {identifier!r}" if not matches else f"Duplicate canonical identity: {identifier!r}")
    return matches[0]


def check_adoptions(path: Path, root: Path = ROOT, *, include_review=False):
    project, repository, branch, entries = load_adoptions(path)
    ref = f"refs/heads/{branch}"
    if git_read(root, "check-ref-format", ref).returncode:
        raise ValueError(f"Invalid canonical branch: {branch!r}")
    head = git_read(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")
    if head.returncode:
        raise ValueError(f"Cannot resolve local canonical branch {ref}")
    canonical_commit = head.stdout.decode("ascii").strip()
    report = {
        "project": project,
        "repository": repository,
        "canonical_ref": ref,
        "canonical_commit": canonical_commit,
        "adoptions": [],
    }

    for entry in entries:
        source = entry["path"]
        effective = entry["effective_revision"]
        row = dict(entry, status="unresolved", canonical_revision=None, issue=None)
        if include_review:
            row["diff"] = None
        else:
            row.pop("deviations")
        try:
            try:
                _, row["canonical_revision"] = source_at(root, canonical_commit, source, "Canonical revision")
            except ValueError:
                pass
            object_type = git_read(root, "cat-file", "-t", effective["commit"])
            if object_type.returncode or object_type.stdout.strip() != b"commit":
                raise ValueError(f"Effective commit {effective['commit']} is unavailable locally")
            effective_bytes, actual = source_at(root, effective["commit"], source, "Effective revision")
            if effective["version"] != actual["version"] or entry["type"] != actual["type"]:
                raise ValueError(
                    f"Recorded version/type differs from the effective source "
                    f"({actual['version']}, {actual['type']})"
                )
            canonical_bytes, row["canonical_revision"] = current_source(root, canonical_commit, actual["id"])
            changed = canonical_bytes != effective_bytes
            if include_review and changed:
                row["diff"] = source_diff(root, effective["commit"], canonical_commit, source, row["canonical_revision"]["path"])
            row["status"] = "different" if changed else "unchanged"
        except ValueError as exc:
            row["issue"] = str(exc)
        report["adoptions"].append(row)
    return report


def print_adoption_report(report, *, include_review=False):
    print(
        f"{report['project']} compared with local {report['canonical_ref']} "
        f"at {report['canonical_commit']}"
    )
    for item in report["adoptions"]:
        canonical = item["canonical_revision"]
        version = canonical["version"] if canonical else "unavailable"
        print(
            f"{item['status']:<10} {item['path']} "
            f"({item['effective_revision']['version']} -> {version}, {item['update_policy']})"
        )
        if item["issue"]:
            print(f"  {item['issue']}")

    if not include_review:
        return
    for item in report["adoptions"]:
        if item["status"] == "unchanged":
            continue
        print(f"\n{item['name']} ({item['status']}, {item['update_policy']})")
        print(f"  Recorded effective commit {item['effective_revision']['commit']}")
        print(f"  Compared canonical commit {report['canonical_commit']}")
        print("  Recorded deviations")
        for deviation in item["deviations"] or ["None recorded."]:
            print("    " + "\n    ".join(deviation.splitlines()))
        if item["diff"]:
            print(item["diff"], end="")
