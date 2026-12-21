import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import patch

from metamod.__main__ import catalog, discover, main, resolve, select

class ModuleTests(unittest.TestCase):
    def test_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            entries = []
            for identifier, kind in (("tool-use-consent", "foundational"), ("foundation", "foundational"), ("workflow", "specialized-workflow"), ("reference", "reference-design"), ("unused", "specialized")):
                path = identifier + ".md"
                (root / path).write_bytes(b"example")
                entries.append(dict(id=identifier, type=kind, path=path, version="0.1.0"))
            package = resolve(entries, ["reference", "workflow", "workflow"], root)
            self.assertEqual([x["id"] for x in package["active"]], ["tool-use-consent", "foundation", "workflow"])
            self.assertEqual([x["id"] for x in package["references"]], ["reference"])
            self.assertEqual(package["source_bytes"], 28)
            self.assertEqual(len(package["active"][0]["sha256"]), 64)
            self.assertEqual(package["active"][0]["content"], "example")
            with self.assertRaises(ValueError):
                resolve(entries, ["unknown"], root)
            with self.assertRaises(ValueError):
                resolve(entries[1:], [], root)

    def test_resolve_cli_lean_and_default(self):
        repo = Path(__file__).resolve().parents[1]

        def package(*arguments):
            command = [sys.executable, "-B", "-X", "utf8", "-m", "metamod",
                       "resolve", *arguments, "--json"]
            return json.loads(subprocess.check_output(command, cwd=repo, encoding="utf-8"))

        self.assertEqual(package("--lean"), resolve(catalog(), ["tool-use-consent"], include_foundations=False))

        selected = ("testing-and-verification", "context-continuity", "creative-collaboration-kit")
        lean = package(*selected, "tool-use-consent", "--lean")
        self.assertEqual(
            [item["id"] for item in lean["active"]],
            ["tool-use-consent", "context-continuity", "testing-and-verification"],
        )
        self.assertEqual([item["id"] for item in lean["references"]], ["creative-collaboration-kit"])
        full = package(*selected)
        self.assertEqual(full, resolve(catalog(), selected))
        self.assertLess(lean["source_bytes"], full["source_bytes"])

    def test_technical_exploration_requires_pafc(self):
        entries = catalog()
        package = resolve(entries, [], include_foundations=False, task_kind="technical-exploration")
        self.assertEqual([x["id"] for x in package["active"]], ["tool-use-consent", "pafc"])
        with self.assertRaisesRegex(ValueError, "Unknown module: pafc"):
            resolve([x for x in entries if x["id"] != "pafc"], [], include_foundations=False, task_kind="technical-exploration")
        repo = Path(__file__).resolve().parents[1]
        result = subprocess.check_output([sys.executable, "-m", "metamod", "resolve", "--lean", "--task-kind", "technical-exploration", "--json"], cwd=repo, encoding="utf-8")
        self.assertEqual(json.loads(result), package)

    def test_consolidated_guidance_keeps_lean_activation_explicit(self):
        repo = Path(__file__).resolve().parents[1]

        def active(*arguments):
            command = [sys.executable, "-B", "-X", "utf8", "-m", "metamod",
                       "resolve", "--lean", "--json", *arguments]
            return [x["id"] for x in json.loads(subprocess.check_output(
                command, cwd=repo, encoding="utf-8"))["active"]]

        self.assertEqual(active("guided-inquiry"), ["tool-use-consent", "guided-inquiry"])
        self.assertCountEqual(active("guided-inquiry", "intent-and-clarity"),
                              ["tool-use-consent", "guided-inquiry", "intent-and-clarity"])
        self.assertCountEqual(active("--task-kind", "technical-exploration",
                                     "existing-knowledge-and-emerging-technologies"),
                              ["tool-use-consent", "pafc", "existing-knowledge-and-emerging-technologies"])

    def test_resolve_cli_lean_requires_consent(self):
        stderr = io.StringIO()
        with patch.object(sys, "argv", ["metamod", "resolve", "--lean"]):
            with patch("metamod.__main__.catalog", return_value=[]), redirect_stderr(stderr):
                with self.assertRaises(SystemExit) as error:
                    main()
        self.assertEqual(error.exception.code, 1)
        self.assertIn("Unknown module: tool-use-consent", stderr.getvalue())

    def test_reference_ranking(self):
        entries = [
            dict(id="kit", name="Creative kit", purpose="Game development", use_when="Building games", type="reference-design"),
            dict(id="docker", name="Docker", purpose="Deployment", use_when="Development", type="specialized-workflow"),
        ]
        result = discover(entries, "developing games")
        self.assertEqual(result[0]["id"], "kit")
        self.assertEqual(result[0]["candidate_kind"], "reference-only")
        self.assertEqual(result[0]["coverage"], 1.0)
        self.assertEqual(result[0]["matched"]["purpose"], ["development", "game"])
        self.assertEqual(discover(entries, "the and"), [])

    def test_discovery_with_project_requests(self):
        entries = catalog()
        scenarios = (
            ("Review this patch for correctness and regressions before merging",
             "code-review-and-change-assurance", "guidance-candidate"),
            ("Package this app so a friend can run it locally with Docker",
             "docker-portable-deployment", "guidance-candidate"),
            ("Set up CI/CD for automated builds and releases",
             "ci-cd-pipeline", "guidance-candidate"),
            ("Add a live inspector to edit app properties",
             "application-property-inspector", "guidance-candidate"),
            ("Implement tunable properties with a developer playground instead of hard-coded adjustments",
             "application-property-inspector", "guidance-candidate"),
            ("Make this draft safe to share externally by removing private details",
             "external-sharing-cleanup", "guidance-candidate"),
            ("Add regression tests for the broken mobile eraser",
             "testing-and-verification", "guidance-candidate"),
            ("Start building a Blender game with a creative collaboration workflow",
             "creative-collaboration-kit", "reference-only"),
            ("Continue the project from another chat without losing decisions or test evidence",
             "context-continuity", "guidance-candidate"),
            ("Review the architecture before I start implementing. Compare component boundaries, data flow, and failure modes.",
             "Development-State-Machine-Workflow", "guidance-candidate"),
            ("A new version must migrate older local workspace files safely. Plan backups, rollback, and restore testing.",
             "data-lifecycle-and-recovery", "guidance-candidate"),
            ("Test a restore from backup after a database schema migration",
             "data-lifecycle-and-recovery", "guidance-candidate"),
            ("Review the architecture notes and find stale assumptions about module discovery.",
             "Future-Workflow-System-and-Metadata-Notes", "reference-only"),
            ("Users say the desktop app crashes. Give me privacy-aware logs and actionable diagnostic reports.",
             "diagnostics-and-observability", "guidance-candidate"),
            ("Troubleshoot an intermittent startup failure with a reproducible bug report and local logs.",
             "diagnostics-and-observability", "guidance-candidate"),
            ("Release the app as a native Windows installer with updates and release notes.",
             "native-release-and-distribution", "guidance-candidate"),
            ("Ship a signed macOS desktop package and test install, upgrade, and uninstall.",
             "native-release-and-distribution", "guidance-candidate"),
            ("Review accessibility for creating and reopening a conversation using only the keyboard. "
             "Check focus order and screen reader labels.",
             "accessibility-and-usability", "guidance-candidate"),
            ("At high zoom the dialog buttons disappear. Check usability, reflow, and whether error messages let users recover.",
             "accessibility-and-usability", "guidance-candidate"),
            ("Can someone complete onboarding without a mouse and recover from an invalid input?",
             "accessibility-and-usability", "guidance-candidate"),
        )
        for query, expected_id, expected_kind in scenarios:
            with self.subTest(query=query):
                best = discover(entries, query)[0]
                self.assertEqual(best["id"], expected_id)
                self.assertEqual(best["candidate_kind"], expected_kind)

    def test_generic_queries_do_not_produce_candidates(self):
        entries = catalog()
        for query in ("Hi, can you help me?", "What is the capital of France?"):
            with self.subTest(query=query):
                self.assertEqual(discover(entries, query), [])

    def test_persistent_identity_survives_rename(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "modules"
            folder.mkdir()
            original = folder / "old.md"
            original.write_text(
                '---\nid: stable\nname: Readable title\naliases: [old]\ntype: specialized\nversion: "0.1.0"\npurpose: Example\nuse_when: Example\n---\n',
                encoding="utf-8")
            (folder / "consumer.md").write_text(
                '---\nid: consumer\nname: Consumer\ntype: specialized\nversion: "0.1.0"\npurpose: Example\nuse_when: Example\nrelated: [stable]\n---\n',
                encoding="utf-8")
            original.rename(folder / "new.md")
            entries = catalog(root)
            for identifier in ("stable", "old", "Readable title"):
                self.assertEqual(select(entries, identifier)["path"], "modules/new.md")
            self.assertEqual(discover(entries, "stable")[0]["id"], "stable")

    def test_folder_discovery_survives_move(self):
        from metamod.__main__ import folders
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = root / "old"
            old.mkdir()
            (old / "_meta.yml").write_text("id: folder-example\nname: Example\ndescription: Guidance\n", encoding="utf-8")
            old.rename(root / "new")
            self.assertEqual(folders(root), [{"id": "folder-example", "name": "Example", "description": "Guidance", "path": "new"}])

    def test_catalog_and_discovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "modules").mkdir()
            (root / "modules" / "example.md").write_text(
                '---\nid: example\nname: Example\ntype: specialized\nversion: "0.1.0"\npurpose: Game development\nuse_when: Building games\n---\n# Example\n',
                encoding="utf-8")
            entries = catalog(root)
            self.assertEqual(select(entries, "example")["path"], "modules/example.md")
            # Purpose matches two words; use_when matches normalized "games".
            self.assertEqual(discover(entries, "game development")[0]["score"], 7)
            self.assertEqual(discover(entries, "unrelated"), [])
            with self.assertRaises(ValueError):
                select(entries, "missing")
            (root / "workflows").mkdir()
            (root / "workflows" / "example.md").write_text(
                (root / "modules" / "example.md").read_text(encoding="utf-8"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate module identifier"):
                catalog(root)

if __name__ == "__main__":
    unittest.main()
