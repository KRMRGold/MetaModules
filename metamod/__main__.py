"""Read-only Meta-Modules discovery, resolution, adoption checks, and evaluations."""
import argparse
import hashlib
import json
import re
import sys
from datetime import date
import yaml
from pathlib import Path

from metamod.compact import resolve_pilot
from metamod.adoptions import check_adoptions, print_adoption_report
from metamod.evaluation import run_evaluation, usage_template, usage_summary, print_usage_summary
from metamod.reliability import reliability_template, run_reliability
from metamod.comparison import run_comparison
from scripts.validate_repository import ROOT, markdown_files, read_front_matter, validate_repository

__version__ = "0.13.0"

def catalog(root=ROOT):
    errors = validate_repository(root)
    if errors:
        raise ValueError("\n".join(errors))
    entries = []
    seen = set()
    for path in markdown_files(root):
        if not any(path.is_relative_to(root / folder) for folder in ("modules", "workflows", "architecture", "instruction-kits")):
            continue
        data, error = read_front_matter(path)
        if error:
            raise ValueError(error)
        if path.is_relative_to(root / "instruction-kits") and (data.get("type") != "reference-design" or any(not isinstance(data.get(k), str) or not data[k].strip() for k in ("name", "version", "purpose", "use_when"))):
            raise ValueError(f"Invalid instruction kit metadata: {path}")
        identifier = data.get("id", path.stem)
        if identifier in seen:
            raise ValueError(f"Duplicate module identifier: {identifier}")
        seen.add(identifier)
        entries.append({"status": data.get("status"), "id": identifier, "aliases": data.get("aliases") or [], "path": path.relative_to(root).as_posix(), **{k: data[k] for k in ("name", "type", "version", "purpose", "use_when")}, "related": data.get("related") or []})
    return entries

def folders(root=ROOT):
    entries = []
    seen = set()
    for path in sorted(root.rglob("_meta.yml")):
        if any(part in {".git", ".venv"} for part in path.relative_to(root).parts):
            continue
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) or not data[k].strip() for k in ("id", "name", "description")):
            raise ValueError(f"Invalid folder metadata: {path}")
        if data["id"] in seen:
            raise ValueError(f"Duplicate folder identifier: {data['id']}")
        seen.add(data["id"])
        entries.append({**data, "path": path.parent.relative_to(root).as_posix()})
    return entries

STOP_WORDS = {
    "a", "an", "and", "are", "be", "before", "can", "could", "do", "for",
    "from", "have", "help", "hello", "hey", "hi", "how", "i", "in", "is",
    "it", "me", "my", "of", "or", "please", "so", "that", "the", "this",
    "to", "want", "what", "when", "where", "which", "who", "why", "will",
    "with", "without", "would", "you", "your",
}
ALIASES = {
    "games": "game", "gaming": "game", "developing": "development",
    "develop": "development", "developer": "development", "developers": "development",
    "chats": "chat", "conversations": "chat", "conversation": "chat",
    "decisions": "decision", "regressions": "regression",
    "tests": "test", "testing": "test",
}

def tokens(value):
    return {ALIASES.get(word, word) for word in re.findall(r"\w+", str(value).casefold()) if word not in STOP_WORDS}

def discover(entries, query):
    words = tokens(query)
    ranked = []
    for entry in entries:
        matches = {}
        score = 0
        for field, weight in (("name", 3), ("purpose", 2), ("use_when", 3)):
            overlap = sorted(words & tokens(entry[field]))
            if overlap:
                matches[field] = overlap
                score += weight * len(overlap)
        if query.casefold() == entry["id"].casefold() or query.casefold() in [str(a).casefold() for a in entry.get("aliases", [])]:
            matches["identity"] = sorted(words)
            score += 10
        if score and words:
            coverage = len(set().union(*map(set, matches.values()))) / len(words)
            ranked.append(dict(entry, score=score, matched=matches, coverage=round(coverage, 3), candidate_kind="reference-only" if entry["type"] == "reference-design" else "guidance-candidate"))
    return sorted(ranked, key=lambda entry: (-entry["coverage"], -entry["score"], entry["id"]))

def discover_pilot(entries, query, signals, limit=None):
    """Explicit task hints for a read-only candidate preview, not activation."""
    signals = [signal.strip() for signal in signals]
    if any(not signal for signal in signals):
        raise ValueError("Task signals must not be empty")
    if limit is not None and limit < 1:
        raise ValueError("Preview limit must be positive")
    ranked = discover(entries, " ".join([query, *signals]))
    return {
        "mode": "experimental-candidate-preview",
        "query": query,
        "signals": signals,
        "total_candidates": len(ranked),
        "omitted_from_preview": max(0, len(ranked) - limit) if limit is not None else 0,
        "candidates": ranked[:limit],
        "boundary": "Candidates only. Required guidance, authority and full canonical retrieval are unchanged.",
    }


def select(entries, identifier):
    for entry in entries:
        if entry["id"] == identifier:
            return entry
    matches = [entry for entry in entries if identifier.casefold() in [str(a).casefold() for a in [entry.get("name", ""), *entry.get("aliases", [])]]]
    if len(matches) == 1:
        return matches[0]
    if matches:
        raise ValueError(f"Ambiguous module: {identifier}")
    raise ValueError(f"Unknown module: {identifier}")

def resolve(entries, identifiers, root=ROOT, include_foundations=True, task_kind=None):
    if task_kind not in (None, "technical-exploration", "simple"):
        raise ValueError(f"Unknown task kind: {task_kind}")
    if task_kind == "technical-exploration":
        identifiers = ["tool-use-consent", "pafc", *identifiers]
    selected = [select(entries, identifier) for identifier in dict.fromkeys(identifiers)]
    if include_foundations:
        select(entries, "tool-use-consent")
        selected = [entry for entry in entries if entry["type"] == "foundational"] + selected
    unique = {entry["id"]: entry for entry in selected}
    def order(entry):
        return (0 if entry["id"] == "tool-use-consent" else 1 if entry["type"] == "foundational" else 2 if entry["type"] == "specialized-workflow" else 3 if entry["type"] == "specialized" else 4, entry["id"])
    package = {"schema_version": "1.0.0", "precedence": [
        "Platform and safety requirements",
        "Hard tool-use boundaries",
        "User direction and confirmed project decisions",
        "Selected workflows, compatible foundations and specialized methods",
        "Advisory references (not active instructions)"
    ], "active": [], "references": []}
    for entry in sorted(unique.values(), key=order):
        raw = (root / entry["path"]).read_bytes()
        item = dict(entry, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), content=raw.decode("utf-8"))
        package["references" if entry["type"] == "reference-design" else "active"].append(item)
    package["source_bytes"] = sum(item["bytes"] for group in ("active", "references") for item in package[group])
    return package

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "catalog", "folders"):
        sub.add_parser(name)
    discovery = sub.add_parser("discover")
    discovery.add_argument("query")
    discovery.add_argument("--signal", action="append", default=[], help="Optional explicit task signal (experimental candidate preview)")
    discovery.add_argument("--limit", type=int, help="Optional preview length (not an activation limit)")
    sub.add_parser("inspect").add_argument("identifier")
    resolver = sub.add_parser("resolve")
    resolver.add_argument("identifier", nargs="*")
    resolver.add_argument("--json", action="store_true")
    resolver.add_argument("--task-kind", choices=("technical-exploration", "simple"), help="Explicit task classification; technical exploration requires PAFC even in lean mode.")
    resolver.add_argument(
        "--lean", action="store_true",
        help="Include tool-use-consent and explicitly requested modules only.",
    )
    for name in ("check-adoptions", "review-adoptions"):
        adoption = sub.add_parser(name)
        adoption.add_argument("record", type=Path, help="Path to a project's guidance-adoptions.yml")
        adoption.add_argument("--json", action="store_true")
    compact = sub.add_parser("compact-pilot", help="Opt-in performance instruction experiment; not normal resolution")
    compact.add_argument("--check-packet", type=Path, help="Validate a previously exported packet against current local sources")
    evaluation = sub.add_parser("evaluate", help="List or score behavior scenarios")
    evaluation_mode = evaluation.add_mutually_exclusive_group()
    evaluation_mode.add_argument("evidence", nargs="?", type=Path, help="Recorded observations in JSON")
    evaluation_mode.add_argument("--template", metavar="SCENARIO", help="Print a blank evidence record")
    evaluation_mode.add_argument("--usage-template", action="store_true", help="Print a blank private task-usage record")
    evaluation_mode.add_argument("--summary", type=Path, metavar="DIRECTORY", help="Summarize private task-usage records")
    evaluation_mode.add_argument("--reliability", type=Path, metavar="RECORD", help="Score a Code Reliability Index record (arXiv:2612.12651, adapted)")
    evaluation_mode.add_argument("--reliability-template", action="store_true", help="Print a blank Code Reliability Index record")
    evaluation_mode.add_argument("--compare", type=Path, metavar="RECORD", help="Compare privately judged matched scenario pairs")
    evaluation_mode.add_argument("--comparison-template", metavar="SCENARIO", help="Print a blank paired comparison record")
    evaluation.add_argument("--days", type=int, help="Summary window in days (default: 7)")
    evaluation.add_argument("--as-of", type=date.fromisoformat, help="Summary end date (default: today)")
    evaluation.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "compact-pilot":
            result = resolve_pilot(packet_path=args.check_packet)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 0 if result["mode"] == "experimental" else 2
        if args.command == "evaluate":
            if args.summary is None and (args.days is not None or args.as_of is not None):
                raise ValueError("--days and --as-of require --summary")
            if args.compare is not None or args.comparison_template is not None:
                return run_comparison(args.compare, args.comparison_template, as_json=args.json)
            if args.reliability_template:
                print(json.dumps(reliability_template(), indent=2, ensure_ascii=False))
                return 0
            if args.reliability is not None:
                return run_reliability(args.reliability, as_json=args.json)
            if args.usage_template:
                print(json.dumps(usage_template(), indent=2, ensure_ascii=False))
                return 0
            if args.summary is not None:
                report = usage_summary(args.summary, days=7 if args.days is None else args.days, as_of=args.as_of)
                if args.json:
                    print(json.dumps(report, indent=2, ensure_ascii=False))
                else:
                    print_usage_summary(report)
                return 0
            return run_evaluation(args.evidence, args.template, as_json=args.json)
        if args.command in {"check-adoptions", "review-adoptions"}:
            include_review = args.command == "review-adoptions"
            report = check_adoptions(args.record, include_review=include_review)
            if args.json:
                print(json.dumps(report, indent=2, ensure_ascii=False))
            else:
                print_adoption_report(report, include_review=include_review)
            return int(any(item["status"] == "unresolved" for item in report["adoptions"]))

        if args.command == "folders":
            print(json.dumps(folders(), indent=2, ensure_ascii=False))
            return 0
        entries = catalog()
        if args.command == "validate":
            print("Repository validation passed.")
        elif args.command == "resolve":
            identifiers = args.identifier
            if args.lean:
                identifiers = ["tool-use-consent", *identifiers]
            package = resolve(entries, identifiers, include_foundations=not args.lean, task_kind=args.task_kind)
            if args.json:
                print(json.dumps(package, indent=2, ensure_ascii=False))
            else:
                print("Precedence: " + " > ".join(package["precedence"]))
                for group in ("active", "references"):
                    print(f"\n=== {group.upper()} ===")
                    for entry in package[group]:
                        print(f"\n--- {entry['path']} | {entry['version']} | SHA256 {entry['sha256']} ---\n")
                        print(entry["content"])
                print(f"\nTotal source bytes: {package['source_bytes']}")
        else:
            if args.command == "catalog":
                result = entries
            elif args.command == "discover":
                result = (discover_pilot(entries, args.query, args.signal, args.limit)
                          if args.signal or args.limit is not None else discover(entries, args.query))
            else:
                result = select(entries, args.identifier)
            print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
