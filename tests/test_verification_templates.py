import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates" / "verification"


class VerificationTemplateTests(unittest.TestCase):
    def test_manual_only_read_only_templates(self):
        expected = {
            "python.yml", "javascript-typescript.yml", "electron.yml",
            "static-website.yml", "godot.yml",
        }
        self.assertEqual({p.name for p in TEMPLATES.glob("*.yml")}, expected)
        for path in sorted(TEMPLATES.glob("*.yml")):
            with self.subTest(template=path.name):
                # BaseLoader preserves the GitHub Actions key "on" as a string.
                workflow = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
                self.assertEqual(workflow["on"], "workflow_dispatch")
                self.assertEqual(workflow["permissions"], {"contents": "read"})
                self.assertEqual(len(workflow["jobs"]), 1)
                for job in workflow["jobs"].values():
                    self.assertNotIn("permissions", job)
                    self.assertNotIn("environment", job)
                    self.assertGreater(int(job["timeout-minutes"]), 0)
                    self.assertLessEqual(int(job["timeout-minutes"]), 30)
                    self.assertIn(job["runs-on"], {"ubuntu-latest", "windows-latest"})
                    checkout = job["steps"][0]
                    self.assertTrue(checkout["uses"].startswith("actions/checkout@"))
                    self.assertEqual(checkout["with"]["persist-credentials"], "false")
                    self.assertTrue(any("run" in step for step in job["steps"]))
                    self.assertTrue(all("continue-on-error" not in step for step in job["steps"]))


if __name__ == "__main__":
    unittest.main()
