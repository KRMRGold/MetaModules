"""Score recorded observations for repeatable MetaModules scenarios."""

import json
from pathlib import Path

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
