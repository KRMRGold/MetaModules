#!/usr/bin/env python3
"""Validate metadata, optional filename-version consistency, and local Markdown links."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_TYPES = {"foundational", "specialized", "specialized-workflow", "reference-design"}
REQUIRED_FIELDS = {"id", "name", "type", "version", "purpose", "use_when"}
LINK_RE = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
SEMVER_RE = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)\Z")
VERSIONED_FILENAME_RE = re.compile(r"-v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)\.md\Z")


def markdown_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if not any(part in {".git", ".venv"} for part in p.parts))


def read_front_matter(path: Path):
    return parse_front_matter(path.read_text(encoding="utf-8"))


def parse_front_matter(text: str):
    text = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff \t\n")
    if not text.startswith("---\n"):
        return None, "missing YAML front matter"
    end = text.find("\n---", 4)
    if end < 0:
        return None, "unterminated YAML front matter"
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as exc:
        return None, f"invalid YAML front matter: {exc}"
    if not isinstance(data, dict):
        return None, "front matter must be a YAML mapping"
    return data, None


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    md_files = markdown_files(root)
    # Reject corrupt Markdown before parsing metadata or checking links.
    for path in md_files:
        rel = path.relative_to(root).as_posix()
        try:
            source = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{rel}: invalid UTF-8")
            continue
        if "\x00" in source:
            errors.append(f"{rel}: contains NUL characters")
    if errors:
        return errors
    metadata_files = [
        p for p in md_files
        if p != root / "README.md"
        and any(p.is_relative_to(root / folder) for folder in ("modules", "workflows", "architecture", "instruction-kits"))
    ]
    if not metadata_files:
        errors.append("No metadata-bearing module/workflow/architecture files found.")
    # Explicit identities survive renames; legacy files retain their existing stem.
    related_targets = set()
    identities = {}
    for path in metadata_files:
        data, error = read_front_matter(path)
        if error:
            continue
        identifier = data.get('id', path.stem)
        if not isinstance(identifier, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', identifier):
            errors.append(f'{path}: invalid stable id')
            continue
        if identifier in identities:
            errors.append(f'Duplicate module identifier: {identifier}')
        identities[identifier] = path
        related_targets.add(identifier)
    lookup = {identifier.casefold(): path for identifier, path in identities.items()}
    for path in metadata_files:
        data, error = read_front_matter(path)
        rel = path.relative_to(root).as_posix()
        if error:
            errors.append(f"{rel}: {error}")
            continue
        missing = sorted(REQUIRED_FIELDS - data.keys())
        if missing:
            errors.append(f"{rel}: missing required fields: {', '.join(missing)}")
        if data.get("type") not in ALLOWED_TYPES:
            errors.append(f"{rel}: unsupported type {data.get('type')!r}; allowed: {', '.join(sorted(ALLOWED_TYPES))}")
        for key in REQUIRED_FIELDS:
            if key in data and (data[key] is None or not str(data[key]).strip()):
                errors.append(f"{rel}: field {key!r} must not be empty")
        aliases = data.get("aliases", [])
        if not isinstance(aliases, list) or any(not isinstance(a, str) or not a.strip() for a in aliases):
            errors.append(f"{rel}: aliases must be a list of non-empty strings")
        else:
            for alias in aliases:
                key = alias.casefold()
                if key in lookup and lookup[key] != path:
                    errors.append(f"{rel}: conflicting alias {alias!r}")
                lookup[key] = path
        related = data.get("related", [])
        if related is not None:
            if not isinstance(related, list):
                errors.append(f"{rel}: field 'related' must be a YAML list of stable identifiers")
            else:
                for slug in related:
                    if not isinstance(slug, str) or slug not in related_targets:
                        errors.append(f"{rel}: related entry {slug!r} does not match an exact, case-sensitive Markdown filename stem or explicit stable id")
        version = data.get("version")
        if version is not None and not SEMVER_RE.fullmatch(str(version)):
            errors.append(f"{rel}: version {version!r} must use MAJOR.MINOR.PATCH SemVer")
        filename_version = VERSIONED_FILENAME_RE.search(path.name)
        if filename_version and version is not None:
            filename_semver = ".".join(filename_version.groups())
            if filename_semver != str(version):
                errors.append(f"{rel}: filename version {filename_semver!r} does not match front matter version {version!r}")

    folder_ids = set()
    for path in sorted(root.rglob("_meta.yml")):
        if any(part in {".git", ".venv"} for part in path.relative_to(root).parts):
            continue
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"{path}: invalid folder YAML: {exc}")
            continue
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) or not data[k].strip() for k in ("id", "name", "description")):
            errors.append(f"{path}: invalid folder metadata")
            continue
        if data["id"] in folder_ids or data["id"] in identities:
            errors.append(f"{path}: duplicate folder identifier {data['id']}")
        folder_ids.add(data["id"])

    # Embedded source links in the consolidated reference resolve against their original files.
    link_files = [
        path for path in md_files
        if path in {root / "README.md", root / "BOOTSTRAP.md"}
        or any(path.is_relative_to(root / folder) for folder in ("modules", "workflows", "architecture", "roadmaps"))
    ]
    for path in link_files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root).as_posix()
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            target = target.split("#", 1)[0].split("?", 1)[0].strip("<>")
            if not target:
                continue
            target_path = (path.parent / unquote(target)).resolve()
            if not target_path.exists():
                errors.append(f"{rel}: broken local link {match.group(1)!r}")
    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
