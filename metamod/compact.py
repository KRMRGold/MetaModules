"""Experimental, revision-bound performance guidance packet; not a resolver."""
import hashlib
import json
from pathlib import Path

from metamod.evaluation import read_json
from scripts.validate_repository import ROOT, parse_front_matter

PILOT = "metamod/compact-pilot.json"
SOURCES = (
    "modules/diagnostics-and-observability.md",
    "workflows/Development-State-Machine-Workflow.md",
)
RULE_IDS = ("perf.baseline", "perf.diagnose", "perf.verify", "perf.privacy", "perf.blocked")


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def serialized(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def canonical_sources(root):
    sources = []
    for path in SOURCES:
        # Normalize LF just as the portable reference generator does.
        content = (root / path).read_text(encoding="utf-8")
        metadata, error = parse_front_matter(content)
        if error or not all(isinstance(metadata.get(k), str) for k in ("id", "version")):
            raise ValueError(f"Canonical source invalid: {path}")
        if "\x00" in content:
            raise ValueError(f"Canonical source invalid: {path}")
        sources.append(dict(path=path, id=metadata["id"], version=metadata["version"],
                            sha256=digest(content), content=content))
    return sources


def build_packet(manifest, sources):
    pins = [{k: v for k, v in source.items() if k != "content"} for source in sources]
    if not isinstance(manifest, dict) or manifest.get("schema_version") != "1.0.0":
        raise ValueError("Unsupported pilot schema")
    if manifest.get("pilot") != "performance-diagnostics" or manifest.get("sources") != pins:
        raise ValueError("Pilot source revision/hash mismatch; review against canonical Markdown")
    if type(manifest.get("revision")) is not int or manifest["revision"] < 1:
        raise ValueError("Invalid pilot revision")
    if not isinstance(manifest.get("trigger"), str) or not manifest["trigger"].strip():
        raise ValueError("Missing trigger")
    rules = manifest.get("rules")
    if not isinstance(rules, list) or any(not isinstance(rule, dict) for rule in rules):
        raise ValueError("Invalid rule list")
    if tuple(rule.get("id") for rule in rules) != RULE_IDS:
        raise ValueError("Incomplete, duplicate or unexpected rule IDs")
    for rule in rules:
        if set(rule) != {"id", "revision", "require", "source"}:
            raise ValueError("Invalid rule fields")
        if type(rule["revision"]) is not int or rule["revision"] < 1:
            raise ValueError("Invalid rule revision")
        if not isinstance(rule["require"], str) or not rule["require"].strip():
            raise ValueError("Missing requirement")
        ref = rule["source"]
        if (not isinstance(ref, list) or len(ref) != 2 or type(ref[0]) is not int
                or not 0 <= ref[0] < len(sources) or not isinstance(ref[1], str)
                or not any(line.lstrip("#").strip() == ref[1] and line.startswith("#")
                           for line in sources[ref[0]]["content"].splitlines())):
            raise ValueError("Invalid canonical section reference")
    packet = dict(schema_version=manifest["schema_version"], pilot=manifest["pilot"],
                  revision=manifest["revision"], sources=pins, trigger=manifest["trigger"],
                  rules=rules, rule_count=len(rules))
    return dict(packet, sha256=digest(serialized(packet)))


def resolve_pilot(root=ROOT, packet_path=None):
    """Return verified experimental packet, or canonical fallback; never partial rules.

    Freshness is relative to the supplied local snapshot, not the remote branch.
    The input packet is never a trusted source of expected hashes or rule IDs.
    """
    sources = canonical_sources(root)  # Missing/unreadable canonical data is a blocker.
    try:
        expected = build_packet(read_json(root / PILOT), sources)
        if packet_path is not None:
            received = read_json(packet_path)
            if serialized(received) not in (serialized(expected), serialized({"mode": "experimental", "packet": expected})):
                raise ValueError("Packet incomplete, changed or stale; reload canonical guidance")
    except (ValueError, OSError) as exc:
        return {"mode": "canonical-fallback", "reason": str(exc), "sources": sources}
    return {"mode": "experimental", "packet": expected}
