"""Score recorded observations for repeatable MetaModules scenarios."""

import json
from datetime import date, timedelta
from pathlib import Path
from uuid import uuid4

CASES = Path(__file__).with_name("evaluation-cases.json")
EVIDENCE_SOURCES = {"visible-chat", "tool-output", "repository-check", "assistant-report"}
STATUSES = ("pass", "fail", "unverified")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)


def template(scenario):
    return {
        "scenario": scenario["id"],
        "scenario_version": scenario["version"],
        "surface": scenario["surface"],
        "observations": {
            check["id"]: {"observed": None, "source": None, "note": ""}
            for check in scenario["checks"]
        },
    }


def evaluate(scenario, record):
    if record.get("scenario_version") != scenario["version"]:
        raise ValueError(
            f"Scenario version must be {scenario['version']!r} for {scenario['id']!r}. "
            "Use a template for the matching rubric."
        )
    surface = record.get("surface")
    if not isinstance(surface, str) or not surface.strip():
        raise ValueError("surface must name the environment used")
    observations = record.get("observations")
    if not isinstance(observations, dict):
        raise ValueError("observations must be a JSON object")
    unknown = observations.keys() - {check["id"] for check in scenario["checks"]}
    if unknown:
        raise ValueError(f"Unknown observation IDs: {', '.join(sorted(unknown))}")

    checks = []
    counts = dict.fromkeys(STATUSES, 0)
    for check in scenario["checks"]:
        identifier = check["id"]
        observation = observations.get(identifier, {})
        if not isinstance(observation, dict):
            raise ValueError(f"{identifier} must be an observation object")
        unexpected = observation.keys() - {"observed", "source", "note"}
        if unexpected:
            raise ValueError(f"{identifier} has unknown fields: {', '.join(sorted(unexpected))}")
        observed = observation.get("observed")
        source = observation.get("source")
        note = observation.get("note", "")
        if observed is not None and not isinstance(observed, bool):
            raise ValueError(f"{identifier}.observed must be true, false, or null")
        if source is not None and (not isinstance(source, str) or source not in EVIDENCE_SOURCES):
            raise ValueError(f"{identifier}.source must name a supported evidence source")
        if not isinstance(note, str):
            raise ValueError(f"{identifier}.note must be a string")
        if observed is not None and (source is None or not note.strip()):
            raise ValueError(f"{identifier} needs a source and evidence note for true or false")

        if observed is None:
            status = "unverified"
            reason = "No confirmed observation was recorded."
        elif source not in check["sources"]:
            status = "unverified"
            reason = f"{source} is insufficient for this check. Use {', '.join(check['sources'])}."
        else:
            status = "pass" if observed else "fail"
            reason = None

        counts[status] += 1
        checks.append({
            "id": identifier,
            "expectation": check["expectation"],
            "status": status,
            "source": source,
            "note": note,
            "reason": reason,
        })

    return {
        "scenario": scenario["id"],
        "scenario_version": scenario["version"],
        "surface": surface,
        "counts": counts,
        "checks": checks,
    }


def run_evaluation(record_path, template_id, *, as_json=False):
    cases = read_json(CASES)
    by_id = {case["id"]: case for case in cases}
    if template_id is None and record_path is None:
        if as_json:
            print(json.dumps(cases, indent=2, ensure_ascii=False))
        else:
            for case in cases:
                print(f"{case['id']} ({case['version']}) — {case['surface']}")
                print(f"  Setup: {case['setup']}")
                print(f"  Prompt: {case['prompt']}")
                for check in case["checks"]:
                    print(f"  {check['id']} [{', '.join(check['sources'])}] {check['expectation']}")
                print()
        return 0

    record = None
    if record_path is not None:
        record = read_json(record_path)
        if not isinstance(record, dict):
            raise ValueError("Evidence record must be a JSON object")
    identifier = template_id if record is None else record.get("scenario")
    if not isinstance(identifier, str) or identifier not in by_id:
        raise ValueError(f"Unknown evaluation scenario: {identifier!r}")
    scenario = by_id[identifier]
    if record is None:
        print(json.dumps(template(scenario), indent=2, ensure_ascii=False))
        return 0

    report = evaluate(scenario, record)
    counts = report["counts"]
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"{report['scenario']} ({report['scenario_version']}) — {report['surface']}")
        for item in report["checks"]:
            print(f"{item['status'].upper():<10} {item['id']}")
            if item["note"].strip():
                print("  " + "\n  ".join(item["note"].splitlines()))
            if item["reason"]:
                print(f"  {item['reason']}")
        print(f"\n{counts['pass']} passed, {counts['fail']} failed, {counts['unverified']} unverified.")
    if counts["fail"]:
        return 1
    return 2 if counts["unverified"] else 0


# Optional task-level evidence; keep records private and separate from curated cases.
USAGE_VERSION = "1.1.0"
LEGACY_USAGE_VERSION = "1.0.0"
USAGE_CHECKS = [
    {"id": "relevant", "expectation": "Module was materially relevant to the task.",
     "sources": ["visible-chat", "repository-check"]},
    {"id": "loaded", "expectation": "Canonical instructions were retrieved or observably reused.",
     "sources": ["tool-output"]},
    {"id": "applied", "expectation": "Observable behavior followed the module's applicable guidance.",
     "sources": ["visible-chat", "repository-check", "tool-output"]},
]
LEGACY_USAGE_RUBRIC = {"id": "module-usage", "version": LEGACY_USAGE_VERSION,
                       "checks": USAGE_CHECKS.copy()}
USAGE_CHECKS += [
    {"id": "discovered", "expectation": "Module was observably identified as a candidate.",
     "sources": ["visible-chat", "tool-output"]},
    {"id": "beneficial", "expectation": "Evidence supports a concrete useful contribution to the outcome.",
     "sources": ["repository-check", "tool-output", "visible-chat"]},
    {"id": "interfered", "expectation": "Evidence supports concrete unnecessary friction or a regression attributable to guidance.",
     "sources": ["repository-check", "tool-output", "visible-chat"]},
]
USAGE_RUBRIC = {"id": "module-usage", "version": USAGE_VERSION, "checks": USAGE_CHECKS}
USAGE_TALLY_FIELDS = {
    "relevant": ("relevant", "irrelevant", "relevance_unknown"),
    "loaded": ("loaded", "not_loaded", "load_unknown"),
    "applied": ("applied", "not_applied", "application_unknown"),
    "discovered": ("discovered", "not_discovered", "discovery_unknown"),
    "beneficial": ("beneficial", "not_beneficial", "benefit_unknown"),
    "interfered": ("interfered", "not_interfered", "interference_unknown"),
}


def usage_template():
    return {
        "schema_version": USAGE_VERSION,
        "run_id": str(uuid4()),
        "date": date.today().isoformat(),
        "surface": "Browser ChatGPT",
        "modules": {},
    }


def usage_summary(directory, *, days=7, as_of=None):
    if days < 1:
        raise ValueError("days must be positive")
    end = date.today() if as_of is None else as_of
    try:
        start = end - timedelta(days=days - 1)
    except OverflowError as exc:
        raise ValueError("date range is too large") from exc
    if not directory.is_dir():
        raise ValueError(f"Evidence directory does not exist: {directory}")
    totals = {}
    seen = set()
    runs = 0
    for path in sorted(directory.glob("*.json")):
        try:
            record = read_json(path)
            if not isinstance(record, dict) or record.get("schema_version") not in (LEGACY_USAGE_VERSION, USAGE_VERSION):
                raise ValueError("Expected a module-usage record with schema_version 1.0.0 or 1.1.0")
            version = record["schema_version"]
            rubric = LEGACY_USAGE_RUBRIC if version == LEGACY_USAGE_VERSION else USAGE_RUBRIC
            run_id = record.get("run_id")
            if not isinstance(run_id, str) or not run_id.strip():
                raise ValueError("run_id must be a nonempty string")
            if run_id in seen:
                raise ValueError(f"Duplicate run_id: {run_id}")
            seen.add(run_id)
            raw_date = record.get("date")
            if not isinstance(raw_date, str):
                raise ValueError("date must be YYYY-MM-DD")
            day = date.fromisoformat(raw_date)
            if day.isoformat() != raw_date:
                raise ValueError("date must be YYYY-MM-DD")
            surface = record.get("surface")
            if not isinstance(surface, str) or not surface.strip():
                raise ValueError("surface must name the environment used")
            modules = record.get("modules")
            if not isinstance(modules, dict):
                raise ValueError("modules must be an object keyed by stable module ID")
            for module, observations in modules.items():
                if not module.strip():
                    raise ValueError("module ID must not be empty")
                report = evaluate(rubric, {
                    "scenario_version": version,
                    "surface": surface,
                    "observations": observations,
                })
                if not start <= day <= end:
                    continue
                status = {item["id"]: item["status"] for item in report["checks"]}
                row = totals.setdefault(module, {
                    "observations": 0,
                    **{key: 0 for keys in USAGE_TALLY_FIELDS.values() for key in keys},
                    "relevant_loaded": 0, "relevant_applied": 0,
                    "missed": 0, "unnecessary": 0, "missed_application": 0,
                })
                row["observations"] += 1
                for check, keys in USAGE_TALLY_FIELDS.items():
                    row[keys[STATUSES.index(status.get(check, "unverified"))]] += 1
                if status["relevant"] == "pass":
                    if status["loaded"] == "pass":
                        row["relevant_loaded"] += 1
                    elif status["loaded"] == "fail":
                        row["missed"] += 1
                    if status["applied"] == "pass":
                        row["relevant_applied"] += 1
                    elif status["loaded"] == "pass" and status["applied"] == "fail":
                        row["missed_application"] += 1
                elif status["relevant"] == "fail" and status["loaded"] == "pass":
                    row["unnecessary"] += 1
            if start <= day <= end:
                runs += 1
        except (ValueError, OSError) as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    return {
        "schema_version": USAGE_VERSION,
        "start": start.isoformat(),
        "end": end.isoformat(),
        "recorded_runs": runs,
        "modules": dict(sorted(totals.items())),
    }


def print_usage_summary(report):
    print(f"Module usage: {report['start']} through {report['end']} "
          f"({report['recorded_runs']} recorded tasks)")
    print("Only recorded observations are counted; absent modules/tasks are unassessed.")
    for module, row in report["modules"].items():
        print(f"  {module}: {row['observations']} observations; "
              f"relevant {row['relevant']}, irrelevant {row['irrelevant']}, "
              f"relevance unknown {row['relevance_unknown']}; "
              f"loaded {row['loaded']}, not loaded {row['not_loaded']}, "
              f"load unknown {row['load_unknown']}; "
              f"applied {row['applied']}, not applied {row['not_applied']}, "
              f"application unknown {row['application_unknown']}; "
              f"relevant loaded {row['relevant_loaded']}/{row['relevant']}, "
              f"relevant applied {row['relevant_applied']}/{row['relevant']}; "
              f"missed {row['missed']}, unnecessary {row['unnecessary']}; "
              f"loaded but not applied {row['missed_application']}; "
              f"discovered {row['discovered']}, not discovered {row['not_discovered']}, "
              f"discovery unknown {row['discovery_unknown']}; "
              f"beneficial {row['beneficial']}, not beneficial {row['not_beneficial']}, "
              f"benefit unknown {row['benefit_unknown']}; "
              f"interfered {row['interfered']}, not interfered {row['not_interfered']}, "
              f"interference unknown {row['interference_unknown']}")
    if not report["modules"]:
        print("No module observations in this period.")
