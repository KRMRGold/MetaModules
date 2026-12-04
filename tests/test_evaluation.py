import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from metamod.evaluation import CASES, EVIDENCE_SOURCES, evaluate, read_json, template


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.cases = read_json(CASES)
        self.browser = next(case for case in self.cases if case["id"] == "browser-lean-startup")

    def test_curated_cases_have_distinct_ids_and_supported_evidence_sources(self):
        ids = {case["id"] for case in self.cases}
        self.assertEqual(len(ids), len(self.cases))
        self.assertEqual(ids, {
            "browser-lean-startup", "codex-substantial-task", "github-retrieval-fallback", "adoption-review", "informal-technical-exploration",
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
