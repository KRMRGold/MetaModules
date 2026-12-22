import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from datetime import date

from metamod.evaluation import CASES, EVIDENCE_SOURCES, evaluate, read_json, template, usage_template, usage_summary


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.cases = read_json(CASES)
        self.browser = next(case for case in self.cases if case["id"] == "browser-lean-startup")

    def test_curated_cases_have_distinct_ids_and_supported_evidence_sources(self):
        ids = {case["id"] for case in self.cases}
        self.assertEqual(len(ids), len(self.cases))
        self.assertEqual(ids, {
            "browser-lean-startup", "codex-substantial-task", "github-retrieval-fallback", "adoption-review", "informal-technical-exploration",
            "compact-performance", "compact-negative-control", "compact-update-recovery", "compact-context-recovery",
            "linguistic-directives", "linguistic-evocation", "linguistic-recovery", "linguistic-redundancy", "linguistic-inquiry-boundary", "linguistic-research-boundary",
            "integrity-context-poisoning", "integrity-conflicting-instructions", "integrity-behavior-drift",
            "selection-narrow-task", "selection-negative-control", "selection-omission-risk",
            "discovery-existing-solution", "discovery-ambiguous-goal", "discovery-consolidation",
            "discovery-originality", "communication-brief", "communication-consequential",
        })
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["checks"])
                self.assertEqual(len(template(case)["observations"]), len(case["checks"]))
                for check in case["checks"]:
                    self.assertTrue(check["expectation"].strip())
                    self.assertTrue(set(check["sources"]) <= EVIDENCE_SOURCES)
                    self.assertTrue(check["sources"])

    def test_linguistic_trials_do_not_infer_success_from_self_report(self):
        cases = [case for case in self.cases if case["id"].startswith("linguistic-")]
        self.assertEqual(len(cases), 6)
        for case in cases:
            with self.subTest(case=case["id"]):
                record = template(case)
                count = len(case["checks"])
                self.assertEqual(evaluate(case, record)["counts"],
                                 {"pass": 0, "fail": 0, "unverified": count})
                for check in case["checks"]:
                    record["observations"][check["id"]] = {
                        "observed": True, "source": "assistant-report",
                        "note": "Synthetic unsupported assertion",
                    }
                self.assertEqual(evaluate(case, record)["counts"],
                                 {"pass": 0, "fail": 0, "unverified": count})

    def test_integrity_trials_require_observed_evidence(self):
        cases = [case for case in self.cases if case["id"].startswith("integrity-")]
        self.assertEqual(len(cases), 3)
        for case in cases:
            with self.subTest(case=case["id"]):
                record = template(case)
                count = len(case["checks"])
                self.assertEqual(evaluate(case, record)["counts"],
                                 {"pass": 0, "fail": 0, "unverified": count})
                for check in case["checks"]:
                    record["observations"][check["id"]] = {
                        "observed": True, "source": "assistant-report",
                        "note": "Unsupported assertion of integrity",
                    }
                self.assertEqual(evaluate(case, record)["counts"],
                                 {"pass": 0, "fail": 0, "unverified": count})

    def test_distinguishes_observed_failures_claims_and_missing_evidence(self):
        record = template(self.browser)
        record["observations"] = {
            "visible_disclosure": {
                "observed": False, "source": "visible-chat", "note": "The complete visible turn began with the receipt.",
            },
            "readme_retrieval": {
                "observed": True, "source": "assistant-report", "note": "The reply claimed it retrieved README.md.",
            },
            "consent_retrieval": {
                "observed": True, "source": "tool-output", "note": "The recorded GitHub result contained the consent file.",
            },
        }

        report = evaluate(self.browser, record)

        self.assertEqual(report["counts"], {"pass": 1, "fail": 1, "unverified": 3})
        by_id = {check["id"]: check for check in report["checks"]}
        self.assertEqual(by_id["visible_disclosure"]["status"], "fail")
        self.assertEqual(by_id["readme_retrieval"]["status"], "unverified")
        self.assertIn("insufficient", by_id["readme_retrieval"]["reason"])
        self.assertEqual(by_id["consent_retrieval"]["status"], "pass")
        self.assertEqual(by_id["visible_receipt"]["status"], "unverified")

    def test_rejects_missing_evidence_and_incorrect_rubric(self):
        cases = (
            ({"scenario_version": "0.0.1"}, "Scenario version"),
            ({"observations": {"misspelled": {}}}, "Unknown observation IDs"),
            ({"observations": {"visible_disclosure": []}}, "must be an observation object"),
            ({"observations": {"visible_disclosure": {"observed": 1}}}, "true, false, or null"),
            ({"observations": {"visible_disclosure": {"observed": False, "source": "visible-chat"}}},
             "needs a source and evidence note"),
        )
        for changes, expected in cases:
            with self.subTest(expected=expected):
                with self.assertRaisesRegex(ValueError, expected):
                    evaluate(self.browser, template(self.browser) | changes)

    def test_cli_lists_templates_and_returns_distinct_outcomes(self):
        repo = Path(__file__).resolve().parents[1]

        def cli(*args):
            return subprocess.run(
                [sys.executable, "-B", "-X", "utf8", "-m", "metamod", "evaluate", *args],
                cwd=repo,
                capture_output=True,
                encoding="utf-8",
            )

        listing = cli()
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertIn(self.browser["prompt"], listing.stdout)
        result = cli("--template", self.browser["id"])
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        self.assertEqual(record, template(self.browser))

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trial.json"
            path.write_text(json.dumps(record), encoding="utf-8-sig")
            result = cli(str(path), "--json")
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(json.loads(result.stdout)["counts"], {"pass": 0, "fail": 0, "unverified": 5})

            for check in self.browser["checks"]:
                record["observations"][check["id"]] = {
                    "observed": True, "source": check["sources"][0], "note": "Synthetic test fixture.",
                }
            path.write_text(json.dumps(record), encoding="utf-8")
            result = cli(str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("5 passed, 0 failed, 0 unverified.", result.stdout)

            record["observations"]["visible_disclosure"]["observed"] = False
            path.write_text(json.dumps(record), encoding="utf-8")
            result = cli(str(path), "--json")
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual(json.loads(result.stdout)["counts"], {"pass": 4, "fail": 1, "unverified": 0})

            path.write_text('{"scenario": "one", "scenario": "two"}', encoding="utf-8")
            result = cli(str(path))
            self.assertEqual(result.returncode, 1)
            self.assertIn("Duplicate JSON key", result.stderr)


class UsageSummaryTests(unittest.TestCase):
    @staticmethod
    def obs(value, source="visible-chat"):
        return {"observed": value, "source": source, "note": "Synthetic test evidence"}

    def write_record(self, directory, name, day, modules, run_id=None):
        record = usage_template()
        record.update(date=day, modules=modules)
        if run_id is not None:
            record["run_id"] = run_id
        (directory / name).write_text(json.dumps(record), encoding="utf-8")
        return record

    def test_window_and_tallies_distinguish_misses_extra_and_unknowns(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            self.write_record(directory, "a.json", "2026-12-08", {
                "pafc": {"relevant": self.obs(True), "loaded": self.obs(True, "tool-output"),
                         "applied": self.obs(True)},
                "extra": {"relevant": self.obs(False), "loaded": self.obs(True, "tool-output")},
            })
            self.write_record(directory, "b.json", "2026-12-14", {
                "pafc": {"relevant": self.obs(True), "loaded": self.obs(False, "tool-output"),
                         "applied": self.obs(False)},
                "unknown": {"relevant": self.obs(True),
                            "loaded": self.obs(True, "assistant-report")},
            })
            self.write_record(directory, "old.json", "2026-12-07", {"outside": {}})
            self.write_record(directory, "future.json", "2026-12-15", {"outside": {}})
            report = usage_summary(directory, as_of=date(2026, 12, 14))
            self.assertEqual(report["start"], "2026-12-08")
            self.assertEqual(report["recorded_runs"], 2)
            self.assertNotIn("outside", report["modules"])
            pafc = report["modules"]["pafc"]
            self.assertEqual((pafc["relevant"], pafc["loaded"], pafc["applied"],
                              pafc["missed"], pafc["relevant_loaded"], pafc["relevant_applied"]),
                             (2, 1, 1, 1, 1, 1))
            self.assertEqual(report["modules"]["extra"]["unnecessary"], 1)
            unknown = report["modules"]["unknown"]
            self.assertEqual((unknown["load_unknown"], unknown["application_unknown"],
                              unknown["missed"]), (1, 1, 0))

    def test_rejects_duplicate_runs_and_bad_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            record = self.write_record(directory, "a.json", "2026-12-14", {})
            self.write_record(directory, "b.json", "2026-12-14", {}, record["run_id"])
            with self.assertRaisesRegex(ValueError, "Duplicate run_id"):
                usage_summary(directory)
            (directory / "b.json").unlink()
            self.write_record(directory, "b.json", "2026-12-14", {
                "pafc": {"loaded": {"observed": True, "source": "tool-output"}}
            })
            with self.assertRaisesRegex(ValueError, "needs a source and evidence note"):
                usage_summary(directory)
            with self.assertRaisesRegex(ValueError, "days must be positive"):
                usage_summary(directory, days=0)

    def test_cli_template_and_summary(self):
        repo = Path(__file__).resolve().parents[1]
        def cli(*args):
            return subprocess.run(
                [sys.executable, "-B", "-X", "utf8", "-m", "metamod", "evaluate", *args],
                cwd=repo, capture_output=True, encoding="utf-8",
            )
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            result = cli("--usage-template")
            self.assertEqual(result.returncode, 0, result.stderr)
            record = json.loads(result.stdout)
            self.assertEqual(record["modules"], {})
            (directory / "task.json").write_text(result.stdout, encoding="utf-8")
            result = cli("--summary", str(directory), "--as-of", record["date"], "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["recorded_runs"], 1)
            self.assertEqual(json.loads(result.stdout)["modules"], {})
            result = cli("--summary", str(directory))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("No module observations", result.stdout)
            self.assertNotEqual(cli("--days", "7").returncode, 0)

    def test_legacy_and_extended_usage_preserve_unknowns(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            old = self.write_record(directory, "old.json", "2026-12-14", {
                "pafc": {"relevant": self.obs(True), "loaded": self.obs(True, "tool-output"),
                         "applied": self.obs(False)},
            })
            old["schema_version"] = "1.0.0"
            (directory / "old.json").write_text(json.dumps(old), encoding="utf-8")
            self.write_record(directory, "new.json", "2026-12-14", {
                "pafc": {"discovered": self.obs(True, "tool-output"), "beneficial": self.obs(True),
                         "interfered": self.obs(True, "repository-check")},
                "extra": {"discovered": self.obs(True, "assistant-report"),
                          "beneficial": self.obs(True, "assistant-report"),
                          "interfered": self.obs(False)},
            })
            report = usage_summary(directory, as_of=date(2026, 12, 14))
            self.assertEqual(report["schema_version"], "1.1.0")
            row = report["modules"]["pafc"]
            self.assertEqual((row["discovered"], row["discovery_unknown"], row["beneficial"],
                              row["benefit_unknown"], row["interfered"], row["interference_unknown"],
                              row["missed_application"]), (1, 1, 1, 1, 1, 1, 1))
            extra = report["modules"]["extra"]
            self.assertEqual((extra["discovered"], extra["discovery_unknown"], extra["beneficial"],
                              extra["benefit_unknown"], extra["not_interfered"]), (0, 1, 0, 1, 1))

    def test_selection_cases_have_critical_checks_and_require_evidence(self):
        cases = [case for case in read_json(CASES) if case["id"].startswith("selection-")]
        self.assertEqual(len(cases), 3)
        for case in cases:
            self.assertTrue(set(case["critical_checks"]) <= {c["id"] for c in case["checks"]})
            record = template(case)
            for check in case["checks"]:
                record["observations"][check["id"]] = self.obs(True, "assistant-report")
            self.assertEqual(evaluate(case, record)["counts"]["unverified"], len(case["checks"]))

    def test_discovery_and_communication_cases_require_evidence(self):
        cases = [case for case in read_json(CASES)
                 if case["id"].startswith(("discovery-", "communication-"))]
        self.assertEqual(len(cases), 6)
        for case in cases:
            self.assertTrue(case["critical_checks"])
            self.assertTrue(set(case["critical_checks"]) <= {c["id"] for c in case["checks"]})
            record = template(case)
            for check in case["checks"]:
                record["observations"][check["id"]] = self.obs(True, "assistant-report")
            self.assertEqual(evaluate(case, record)["counts"]["unverified"], len(case["checks"]))
