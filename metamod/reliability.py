"""Code Reliability Index (CRI) scoring for recorded AI coding sessions.

Adapted from Kavathekar et al., "Measuring the Mistakes: Evaluating Code
Hallucinations in LLMs" (arXiv:2612.12651, accepted EACL 2027). The paper
classifies code hallucinations into four categories (after CodeHalu,
Tian et al. 2025) and combines executability, functional correctness,
structural quality, and resource efficiency into a 0-100 severity score
where lower is better. Logic hallucinations dominated its results
(up to 76.4% of failures; other types at most 20%).

This is an adaptation for session/cluster evidence, not the paper's
benchmark formula: recorded failure counts per category are converted to
transparent penalty points. Logic hallucinations are always reported as
their own category. A fifth category, compliance evidence, is a
MetaModules addition (not from the paper): missing evidence that modules
were loaded or receipts produced is scored visibly and never inferred.
"""

import json

# Penalty points available per category; weights sum to 100.
# Logic is weighted heaviest, mirroring the paper's finding that logic
# hallucinations are the dominant and most consequential failure type.
CATEGORIES = {
    "logic": {
        "weight": 40,
        "label": "Logic hallucinations",
        "definition": "Discrepancies between expected and actual execution "
                      "outcomes, or incoherent control flow.",
        "source": "arXiv:2612.12651 (CodeHalu taxonomy)",
    },
    "mapping": {
        "weight": 15,
        "label": "Mapping hallucinations",
        "definition": "Inconsistencies in mapping data types, values, or "
                      "structures during data operations.",
        "source": "arXiv:2612.12651 (CodeHalu taxonomy)",
    },
    "naming": {
        "weight": 15,
        "label": "Naming hallucinations",
        "definition": "Inaccuracies in naming, scope, or existence of "
                      "variables, attributes, APIs, and modules.",
        "source": "arXiv:2612.12651 (CodeHalu taxonomy)",
    },
    "resource": {
        "weight": 10,
        "label": "Resource hallucinations",
        "definition": "Failures from ignoring physical constraints or "
                      "computational boundaries.",
        "source": "arXiv:2612.12651 (CodeHalu taxonomy)",
    },
    "compliance_evidence": {
        "weight": 20,
        "label": "Compliance evidence gaps",
        "definition": "Missing evidence that required instructions were "
                      "loaded or process receipts produced. Unconfirmed "
                      "loading is scored, never assumed compliant.",
        "source": "MetaModules addition (not from the paper)",
    },
}

LOADING_STATES = ("confirmed", "unconfirmed", "absent")
# Each recorded failure costs this fraction of the category weight,
# capped at the full weight (diminishing returns beyond saturation).
FAILURE_FRACTION = 0.5


def _category_penalty(category, failures):
    weight = CATEGORIES[category]["weight"]
    return round(weight * min(1.0, failures * FAILURE_FRACTION), 2)


def score_cluster(cluster):
    if not isinstance(cluster, dict):
        raise ValueError("Each cluster must be a JSON object")
    identifier = cluster.get("id")
    name = cluster.get("name")
    if not isinstance(identifier, str) or not identifier.strip():
        raise ValueError("Each cluster needs a nonempty id")
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"{identifier} needs a nonempty name")
    loading = cluster.get("module_loading", "unconfirmed")
    if loading not in LOADING_STATES:
        raise ValueError(
            f"{identifier}.module_loading must be one of {', '.join(LOADING_STATES)}")
    failures = cluster.get("failures", {})
    if not isinstance(failures, dict):
        raise ValueError(f"{identifier}.failures must be a JSON object")
    unknown = failures.keys() - CATEGORIES.keys()
    if unknown:
        raise ValueError(f"{identifier} has unknown categories: {', '.join(sorted(unknown))}")
    breakdown = {}
    for category in CATEGORIES:
        count = failures.get(category, 0)
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise ValueError(f"{identifier}.failures.{category} must be a nonnegative integer")
        breakdown[category] = {
            "failures": count,
            "penalty": _category_penalty(category, count),
            "weight": CATEGORIES[category]["weight"],
        }
    # Unconfirmed/absent module loading is itself a compliance-evidence
    # failure unless the record already counted one explicitly.
    if loading != "confirmed" and breakdown["compliance_evidence"]["failures"] == 0:
        breakdown["compliance_evidence"]["failures"] = 1
        breakdown["compliance_evidence"]["penalty"] = _category_penalty(
            "compliance_evidence", 1)
        breakdown["compliance_evidence"]["inferred_from_loading"] = True
    severity = round(sum(item["penalty"] for item in breakdown.values()), 2)
    return {
        "id": identifier,
        "name": name,
        "module_loading": loading,
        "severity": severity,               # 0-100, lower is better (paper)
        "reliability": round(100 - severity, 2),
        "logic_hallucinations": breakdown["logic"]["failures"],
        "breakdown": breakdown,
        "note": cluster.get("note", ""),
    }


def score_record(record):
    if not isinstance(record, dict):
        raise ValueError("Reliability record must be a JSON object")
    clusters = record.get("clusters")
    if not isinstance(clusters, list) or not clusters:
        raise ValueError("Reliability record needs a nonempty clusters list")
    scored = [score_cluster(cluster) for cluster in clusters]
    ids = [item["id"] for item in scored]
    if len(set(ids)) != len(ids):
        raise ValueError("Cluster ids must be unique")
    totals = {
        category: {
            "failures": sum(item["breakdown"][category]["failures"] for item in scored),
            "penalty": round(sum(item["breakdown"][category]["penalty"] for item in scored), 2),
        }
        for category in CATEGORIES
    }
    mean_severity = round(sum(item["severity"] for item in scored) / len(scored), 2)
    return {
        "title": record.get("title", "Code Reliability Index"),
        "basis": "Adapted from arXiv:2612.12651; compliance_evidence is a "
                 "MetaModules addition. Severity 0-100, lower is better.",
        "clusters": scored,
        "category_totals": totals,
        "logic_hallucinations_total": totals["logic"]["failures"],
        "module_loading_confirmed": sum(
            1 for item in scored if item["module_loading"] == "confirmed"),
        "module_loading_total": len(scored),
        "mean_severity": mean_severity,
        "mean_reliability": round(100 - mean_severity, 2),
    }


def reliability_template():
    return {
        "title": "Code Reliability Index — <session>",
        "clusters": [{
            "id": "cluster-1",
            "name": "<task cluster>",
            "module_loading": "unconfirmed",
            "failures": {"logic": 0, "mapping": 0, "naming": 0,
                         "resource": 0, "compliance_evidence": 0},
            "note": "Evidence for each counted failure.",
        }],
    }


def print_reliability(report):
    print(report["title"])
    print(report["basis"])
    print(f"Module loading confirmed: {report['module_loading_confirmed']}"
          f"/{report['module_loading_total']} clusters "
          "(unconfirmed is scored, never assumed compliant)")
    for item in report["clusters"]:
        parts = ", ".join(
            f"{category} {data['failures']} (-{data['penalty']:g})"
            for category, data in item["breakdown"].items())
        print(f"\n{item['id']} {item['name']}")
        print(f"  severity {item['severity']:g}/100, "
              f"reliability {item['reliability']:g}/100, "
              f"module loading: {item['module_loading']}, "
              f"logic hallucinations: {item['logic_hallucinations']}")
        print(f"  {parts}")
        if item["note"]:
            print(f"  {item['note']}")
    totals = ", ".join(
        f"{category} {data['failures']} failures"
        for category, data in report["category_totals"].items())
    print(f"\nTotals: {totals}")
    print(f"Logic hallucinations (separate): {report['logic_hallucinations_total']}")
    print(f"Mean severity {report['mean_severity']:g}/100, "
          f"mean reliability {report['mean_reliability']:g}/100")


def run_reliability(record_path, *, as_json=False):
    from metamod.evaluation import read_json
    report = score_record(read_json(record_path))
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_reliability(report)
    return 0
