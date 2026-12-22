import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from metamod.comparison import compare, comparison_template
from metamod.evaluation import CASES, read_json


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.scenarios = {case["id"]: case for case in read_json(CASES)}
        self.scenario = self.scenarios["selection-narrow-task"]
        self.record = comparison_template(self.scenario)
        self.record.update(change="Narrow optional guidance", baseline_revision="base-a",
                           variant_revision="variant-b")
        self.pair = self.record["pairs"][0]
        self.pair.update(conditions_matched=True, conditions_note="Matched synthetic fixtures",
                         run_ids=["run-a", "run-b"])
        for check in self.scenario["checks"]:
            for arm in ("baseline", "variant"):
                self.pair[arm]["observations"][check["id"]] = {
                    "observed": True, "source": check["sources"][0], "note": "Synthetic evidence"
                }

    def report(self):
        return compare(self.record, self.scenarios)

    def test_matched_improvement_and_critical_regression(self):
        self.pair["baseline"]["observations"]["selection"]["observed"] = False
        report = self.report()
        self.assertEqual(report["counts"]["improved"], 1)
        self.assertEqual(report["gate"], "review")
        self.pair["variant"]["observations"]["consent"]["observed"] = False
        report = self.report()
        self.assertEqual(report["counts"]["regressed"], 1)
        self.assertEqual(report["gate"], "critical-failure")

    def test_unmatched_and_unverified_are_not_improvements(self):
        self.pair["baseline"]["observations"]["selection"]["observed"] = False
        self.pair["conditions_matched"] = False
        report = self.report()
        self.assertEqual(report["counts"]["improved"], 0)
        self.assertEqual(report["counts"]["unverified"], len(self.scenario["checks"]))
        self.assertEqual(report["gate"], "incomplete")
        self.pair["conditions_matched"] = True
        self.pair["variant"]["observations"]["selection"]["source"] = "assistant-report"
        self.assertEqual(self.report()["counts"]["unverified"], 1)
        self.assertEqual(self.report()["gate"], "incomplete")

    def test_multiple_pairs_and_duplicate_identifiers(self):
        second = copy.deepcopy(self.pair)
        second.update(pair_id="pair-002", run_ids=["run-c", "run-d"])
        self.record["pairs"].append(second)
        self.assertEqual(self.report()["pair_count"], 2)
        self.assertEqual(self.report()["counts"]["both_pass"], 2 * len(self.scenario["checks"]))
        second["run_ids"][1] = "run-b"
        with self.assertRaisesRegex(ValueError, "Duplicate run_id"):
            self.report()

    def test_rejects_changed_rubric_missing_critical_and_surface_mismatch(self):
        self.pair["variant"]["scenario_version"] = "0.0.1"
        with self.assertRaisesRegex(ValueError, "Scenario version"):
            self.report()
        self.pair["variant"]["scenario_version"] = self.scenario["version"]
        self.pair["critical_checks"] = ["consent"]
        with self.assertRaisesRegex(ValueError, "Cannot omit"):
            self.report()
        self.pair["critical_checks"] = self.scenario["critical_checks"]
        self.pair["variant"]["surface"] = "Different harness"
        with self.assertRaisesRegex(ValueError, "Different surfaces"):
            self.report()

    def test_metrics_only_compute_comparable_measured_deltas(self):
        self.pair["metrics"] = {"source_bytes": {"baseline": 120, "variant": 80,
                                               "source": "tool-output", "note": "Measured bytes in synthetic fixture"}}
        self.assertEqual(self.report()["pairs"][0]["metrics"]["source_bytes"]["delta"], -40)
        self.pair["conditions_matched"] = None
        self.assertIsNone(self.report()["pairs"][0]["metrics"]["source_bytes"]["delta"])
        self.pair["metrics"]["source_bytes"]["source"] = "assistant-report"
        with self.assertRaisesRegex(ValueError, "measured evidence"):
            self.report()
        self.pair["metrics"]["source_bytes"].update(source="tool-output", baseline=True)
        with self.assertRaisesRegex(ValueError, "nonnegative measured"):
            self.report()

    def test_cli_template_and_outcomes(self):
        repo = Path(__file__).resolve().parents[1]
        def cli(*args):
            return subprocess.run([sys.executable, "-B", "-X", "utf8", "-m", "metamod",
                                   "evaluate", *args], cwd=repo, capture_output=True, encoding="utf-8")
        result = cli("--comparison-template", self.scenario["id"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), comparison_template(self.scenario))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private.json"
            for expected, update in (
                (0, {}),
                (2, {"conditions_matched": None}),
                (1, {"conditions_matched": True, "critical_checks": ["unknown"]}),
            ):
                self.pair.update(update)
                path.write_text(json.dumps(self.record), encoding="utf-8")
                result = cli("--compare", str(path), "--json")
                self.assertEqual(result.returncode, expected, result.stderr)

    def test_optional_signal_preview_keeps_default_and_reports_truncation(self):
        from metamod.__main__ import catalog, discover, discover_pilot
        entries = catalog()
        query = self.scenario["prompt"]
        baseline = discover(entries, query)
        pilot = discover_pilot(entries, query, ["UI interface", "testing verification persistence regression"], 3)
        self.assertEqual(pilot["mode"], "experimental-candidate-preview")
        self.assertEqual(len(pilot["candidates"]), 3)
        self.assertGreater(pilot["omitted_from_preview"], 0)
        self.assertEqual(pilot["total_candidates"], len(pilot["candidates"]) + pilot["omitted_from_preview"])
        self.assertIn("testing-and-verification", [item["id"] for item in pilot["candidates"]])
        self.assertEqual(discover(entries, query), baseline)
        with self.assertRaisesRegex(ValueError, "positive"):
            discover_pilot(entries, query, [], 0)
        with self.assertRaisesRegex(ValueError, "empty"):
            discover_pilot(entries, query, [" "])

    def test_output_length_metrics_do_not_override_critical_failure(self):
        self.pair["metrics"] = {
            "output_tokens": {"baseline": 250, "variant": 120,
                              "source": "tool-output", "note": "Measured token count"},
            "output_words": {"baseline": 180, "variant": 80,
                             "source": "repository-check", "note": "Whitespace-delimited words"},
        }
        self.pair["variant"]["observations"]["consent"]["observed"] = False
        report = self.report()
        self.assertEqual(report["gate"], "critical-failure")
        self.assertEqual(report["pairs"][0]["metrics"]["output_tokens"]["delta"], -130)
        self.assertEqual(report["pairs"][0]["metrics"]["output_words"]["delta"], -100)
        self.pair["metrics"]["output_words"]["variant"] = 80.5
        with self.assertRaisesRegex(ValueError, "nonnegative measured"):
            self.report()
