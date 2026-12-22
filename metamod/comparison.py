"""Read-only paired comparison of privately judged scenario records."""
import json
import math

from metamod.evaluation import CASES, evaluate, read_json, template

VERSION = "1.0.0"
TRANSITIONS = ("improved", "regressed", "both_pass", "both_fail", "unverified")
METRICS = {"source_bytes", "input_tokens", "output_tokens", "output_words", "elapsed_seconds"}


def comparison_template(scenario):
    return {
        "schema_version": VERSION,
        "change": "",
        "baseline_revision": "",
        "variant_revision": "",
        "pairs": [{
            "pair_id": "pair-001",
            "conditions_matched": None,
            "conditions_note": "",
            "run_ids": ["", ""],
            "critical_checks": scenario.get("critical_checks", []),
            "metrics": {},
            "baseline": template(scenario),
            "variant": template(scenario),
        }],
    }


def _required_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")
    return value


def _object(value, label, fields):
    if not isinstance(value, dict) or value.keys() != set(fields):
        raise ValueError(f"{label} requires exactly: {', '.join(fields)}")
    return value


def _compare_metrics(metrics, matched):
    if not isinstance(metrics, dict) or metrics.keys() - METRICS:
        raise ValueError("metrics must be an object with supported metric names")
    result = {}
    for name, metric in metrics.items():
        _object(metric, name, ("baseline", "variant", "source", "note"))
        for value in (metric["baseline"], metric["variant"]):
            if value is None:
                continue
            if (type(value) not in (int, float) or (type(value) is float and not math.isfinite(value)) or value < 0
                    or (name != "elapsed_seconds" and type(value) is not int)):
                raise ValueError(f"{name} requires nonnegative measured values or null")
        if metric["source"] not in ("tool-output", "repository-check"):
            raise ValueError(f"{name} requires measured evidence")
        _required_text(metric["note"], f"{name}.note")
        before, after = metric["baseline"], metric["variant"]
        result[name] = {**metric, "delta": after - before
                        if matched is True and before is not None and after is not None else None}
    return result


def compare(record, scenarios):
    _object(record, "Comparison record",
            ("schema_version", "change", "baseline_revision", "variant_revision", "pairs"))
    if record["schema_version"] != VERSION:
        raise ValueError(f"Expected comparison schema_version {VERSION}")
    for field in ("change", "baseline_revision", "variant_revision"):
        _required_text(record[field], field)
    if record["baseline_revision"] == record["variant_revision"]:
        raise ValueError("Record distinct exact instruction/configuration revisions")
    pairs = record["pairs"]
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("pairs must contain at least one pair")
    counts = dict.fromkeys(TRANSITIONS, 0)
    results = []
    pair_ids, run_ids = set(), set()
    critical_failure = False
    incomplete = False
    for pair in pairs:
        _object(pair, "Pair", ("pair_id", "conditions_matched", "conditions_note",
                               "run_ids", "critical_checks", "baseline", "variant", "metrics"))
        identifier = _required_text(pair["pair_id"], "pair_id")
        if identifier in pair_ids:
            raise ValueError(f"Duplicate pair_id: {identifier}")
        pair_ids.add(identifier)
        ids = pair["run_ids"]
        if not isinstance(ids, list) or len(ids) != 2:
            raise ValueError("run_ids must contain baseline and variant run IDs")
        for run_id in ids:
            _required_text(run_id, "run_id")
            if run_id in run_ids:
                raise ValueError(f"Duplicate run_id: {run_id}")
            run_ids.add(run_id)
        matched = pair["conditions_matched"]
        if matched is not None and not isinstance(matched, bool):
            raise ValueError("conditions_matched must be true, false, or null")
        _required_text(pair["conditions_note"], "conditions_note")
        baseline, variant = pair["baseline"], pair["variant"]
        if not isinstance(baseline, dict) or not isinstance(variant, dict):
            raise ValueError("Both arms must be scenario evidence records")
        scenario_id = baseline.get("scenario")
        if not isinstance(scenario_id, str) or scenario_id not in scenarios or scenario_id != variant.get("scenario"):
            raise ValueError("Both arms must use the same known scenario")
        scenario = scenarios[scenario_id]
        a, b = evaluate(scenario, baseline), evaluate(scenario, variant)
        if a["surface"] != b["surface"] and matched is True:
            raise ValueError("Different surfaces cannot be marked as matched")
        critical = pair["critical_checks"]
        allowed = {check["id"] for check in scenario["checks"]}
        if (not isinstance(critical, list) or not critical or
                any(not isinstance(key, str) or key not in allowed for key in critical) or
                len(critical) != len(set(critical))):
            raise ValueError("critical_checks must be unique known check IDs and nonempty")
        if not set(scenario.get("critical_checks", [])) <= set(critical):
            raise ValueError("Cannot omit scenario-defined critical checks")
        checks = []
        for left, right in zip(a["checks"], b["checks"]):
            key = left["id"]
            before, after = left["status"], right["status"]
            if key in critical and after == "fail":
                critical_failure = True
            if matched is not True or "unverified" in (before, after):
                transition = "unverified"
            elif before == after:
                transition = "both_pass" if before == "pass" else "both_fail"
            else:
                transition = "improved" if after == "pass" else "regressed"
            counts[transition] += 1
            incomplete |= transition == "unverified"
            checks.append({"id": key, "critical": key in critical,
                           "baseline": before, "variant": after, "transition": transition})
        results.append({"pair_id": identifier, "scenario": scenario_id,
                        "scenario_version": scenario["version"], "conditions_matched": matched,
                        "conditions_note": pair["conditions_note"], "checks": checks,
                        "metrics": _compare_metrics(pair["metrics"], matched)})
    # Passing evidence is eligible for human review, never automatic adoption.
    gate = ("critical-failure" if critical_failure else
            "regression" if counts["regressed"] else
            "incomplete" if incomplete else "review")
    return {"schema_version": VERSION, "change": record["change"],
            "baseline_revision": record["baseline_revision"],
            "variant_revision": record["variant_revision"], "pair_count": len(results),
            "counts": counts, "gate": gate, "pairs": results}


def run_comparison(path, scenario_id, *, as_json=False):
    scenarios = {case["id"]: case for case in read_json(CASES)}
    if scenario_id is not None:
        if scenario_id not in scenarios:
            raise ValueError(f"Unknown evaluation scenario: {scenario_id!r}")
        print(json.dumps(comparison_template(scenarios[scenario_id]), indent=2, ensure_ascii=False))
        return 0
    report = compare(read_json(path), scenarios)
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Paired comparison: {report['change']} ({report['pair_count']} pairs)")
        for pair in report["pairs"]:
            print(f"  {pair['pair_id']} — {pair['scenario']} ({pair['scenario_version']})")
            for check in pair["checks"]:
                print(f"    {check['id']}: {check['baseline']} → {check['variant']} "
                      f"({check['transition']}{', critical' if check['critical'] else ''})")
            for name, metric in pair["metrics"].items():
                delta = metric["delta"]
                print(f"    {name}: {metric['baseline']} → {metric['variant']} "
                      f"(delta {delta if delta is not None else 'unknown'})")
        print(", ".join(f"{key}: {value}" for key, value in report["counts"].items()))
        print(f"Gate: {report['gate']}. Human review required; no automatic adoption.")
    return 1 if report["gate"] in ("critical-failure", "regression") else 2 if report["gate"] == "incomplete" else 0
