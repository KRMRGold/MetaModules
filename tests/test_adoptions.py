import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import yaml

from metamod.adoptions import check_adoptions, load_adoptions, print_adoption_report


class AdoptionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        directory = Path(temporary.name)
        self.repo = directory / "meta-modules"
        self.repo.mkdir()
        self.record = directory / "guidance-adoptions.yml"

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.repo, check=True, capture_output=True, text=True
        ).stdout.strip()

    def write_source(self, filename, body, version="0.1.0"):
        path = self.repo / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f'---\ntype: specialized\nversion: "{version}"\n---\n{body}\n',
            encoding="utf-8",
            newline="\n",
        )
        return path

    def commit(self, message):
        self.git("add", ".")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def init_git(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "MetaModules test")
        self.git("config", "user.email", "tests@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", ".git/no-hooks")

    def adoption(self, path, sha, policy="follow-current", version="0.1.0"):
        return {
            "name": Path(path).stem,
            "type": "specialized",
            "source": {"path": path},
            "initial_adoption": {"commit": sha, "version": "0.1.0"},
            "effective_revision": {"commit": sha, "version": version},
            "update_policy": policy,
            "deviations": [],
        }

    def record_data(self, *entries):
        return {
            "schema_version": "1",
            "project": "Test app",
            "guidance_source": {"repository": "example-org/guidance-library", "canonical_branch": "main"},
            "adoptions": list(entries),
        }

    def save_record(self, data):
        self.record.write_text(yaml.safe_dump(data), encoding="utf-8")

    def test_compares_committed_bytes_and_preserves_policy_and_working_files(self):
        self.init_git()
        changed = "modules/changed.md"
        steady = "modules/steady.md"
        self.write_source(changed, "Original instructions.")
        self.write_source(steady, "Same instructions.")
        effective = self.commit("Adopt guidance")

        self.write_source(changed, "Revised instructions, same version.")
        canonical = self.commit("Change one adopted file")
        self.git("checkout", "--detach", effective)
        draft = self.write_source(changed, "Working-tree draft.", version="9.0.0")
        self.save_record(self.record_data(
            self.adoption(changed, effective, policy="pinned"),
            self.adoption(steady, effective, policy="local-adaptation"),
        ))
        before = self.record.read_bytes()

        report = check_adoptions(self.record, self.repo)

        self.assertEqual(report["canonical_ref"], "refs/heads/main")
        self.assertEqual(report["canonical_commit"], canonical)
        first, second = report["adoptions"]
        self.assertEqual(first["status"], "different")
        self.assertEqual(first["update_policy"], "pinned")
        self.assertEqual(first["effective_revision"]["commit"], effective)
        self.assertEqual(first["canonical_revision"]["version"], "0.1.0")
        self.assertEqual(second["status"], "unchanged")
        self.assertEqual(second["update_policy"], "local-adaptation")
        self.assertEqual(self.record.read_bytes(), before)
        self.assertIn("Working-tree draft.", draft.read_text(encoding="utf-8"))
        self.assertEqual(self.git("rev-parse", "HEAD"), effective)

    def test_review_shows_exact_path_diffs_and_recorded_deviations(self):
        self.init_git()
        changed = "modules/change[v].md"
        nearby = "modules/changev.md"
        steady = "modules/steady.md"
        for path in (changed, nearby, steady):
            self.write_source(path, "Original text.")
        effective = self.commit("Adopt guidance")

        self.write_source(changed, "Canonical revision.", version="0.2.0")
        self.write_source(nearby, "A different file changed too.")
        canonical = self.commit("Update the guidance")
        self.write_source(changed, "Uncommitted draft.", version="9.0.0")
        pinned = self.adoption(changed, effective, policy="pinned")
        pinned["deviations"] = ["Keep the local review step.\nUse the existing milestone record."]
        self.save_record(self.record_data(pinned, self.adoption(steady, effective)))
        before = self.record.read_bytes()

        fast_report = check_adoptions(self.record, self.repo)
        self.assertNotIn("deviations", fast_report["adoptions"][0])
        self.assertNotIn("diff", fast_report["adoptions"][0])
        review = check_adoptions(self.record, self.repo, include_review=True)
        first, second = review["adoptions"]
        self.assertEqual(first["effective_revision"]["commit"], effective)
        self.assertEqual(first["canonical_revision"]["commit"], canonical)
        self.assertEqual(first["update_policy"], "pinned")
        self.assertEqual(first["deviations"], pinned["deviations"])
        self.assertIn("-Original text.", first["diff"])
        self.assertIn("+Canonical revision.", first["diff"])
        self.assertNotIn("A different file changed too.", first["diff"])
        self.assertNotIn("Uncommitted draft.", first["diff"])
        self.assertIsNone(second["diff"])
        self.assertEqual(self.record.read_bytes(), before)

        output = io.StringIO()
        with redirect_stdout(output):
            print_adoption_report(review, include_review=True)
        text = output.getvalue()
        self.assertIn("different, pinned", text)
        self.assertIn(f"Recorded effective commit {effective}", text)
        self.assertIn(f"Compared canonical commit {canonical}", text)
        self.assertIn("Keep the local review step.\n    Use the existing milestone record.", text)
        self.assertIn("+Canonical revision.", text)

    def test_reports_unavailable_commits_paths_and_metadata_per_entry(self):
        self.init_git()
        paths = [f"modules/{name}.md" for name in ("missing-commit", "removed", "bad-version", "valid")]
        for path in paths:
            self.write_source(path, "Guidance.")
        effective = self.commit("Adopt four files")
        (self.repo / paths[1]).unlink()
        self.commit("Remove one file")
        self.save_record(self.record_data(
            self.adoption(paths[0], "1" * 40),
            self.adoption(paths[1], effective),
            self.adoption(paths[2], effective, version="9.0.0"),
            self.adoption(paths[3], effective),
        ))

        rows = check_adoptions(self.record, self.repo)["adoptions"]

        self.assertEqual([row["status"] for row in rows], [
            "unresolved", "unresolved", "unresolved", "unchanged",
        ])
        self.assertIn("unavailable locally", rows[0]["issue"])
        self.assertIn("Canonical revision has no readable file", rows[1]["issue"])
        self.assertIn("Recorded version/type differs", rows[2]["issue"])
        self.assertEqual(rows[0]["canonical_revision"]["version"], "0.1.0")
        self.assertIsNone(rows[1]["canonical_revision"])
        preview = check_adoptions(self.record, self.repo, include_review=True)["adoptions"]
        self.assertEqual([row["status"] for row in preview], [row["status"] for row in rows])
        self.assertTrue(all(row["diff"] is None for row in preview))

    def test_rejects_malformed_records_before_reading_git(self):
        item = self.adoption("modules/example.md", "1" * 40)
        base = self.record_data(item)
        cases = (
            ({"schema_version": 1}, "schema_version"),
            ({"guidance_source": {"repository": "example/other/extra", "canonical_branch": "main"}},
             "guidance_source.repository"),
            ({"adoptions": [item, item]}, "Guidance path appears more than once"),
            ({"adoptions": [dict(item, update_policy="automatic")]}, "update_policy"),
            ({"adoptions": [dict(item, source={"path": "modules/../README.md"})]}, "source.path"),
            ({"adoptions": [dict(item, effective_revision={"version": "0.1.0", "commit": "HEAD"})]},
             "full Git commit SHA"),
        )
        for override, expected in cases:
            with self.subTest(expected=expected):
                self.save_record(base | override)
                with self.assertRaisesRegex(ValueError, expected):
                    load_adoptions(self.record)

        self.save_record(base)
        with self.record.open("a", encoding="utf-8") as out:
            out.write("project: Duplicate\n")
        with self.assertRaisesRegex(ValueError, "Duplicate YAML key"):
            load_adoptions(self.record)

    def test_repository_identity_is_portable_and_entry_sources_must_match(self):
        self.init_git()
        path = "modules/example.md"
        self.write_source(path, "Guidance.")
        effective = self.commit("Adopt guidance")
        item = self.adoption(path, effective)
        data = self.record_data(item)
        data["guidance_source"]["repository"] = "new-owner/new-library"
        item["source"]["repository"] = "NEW-OWNER/NEW-LIBRARY"
        self.save_record(data)
        report = check_adoptions(self.record, self.repo)
        self.assertEqual(report["repository"], "new-owner/new-library")
        self.assertEqual(report["adoptions"][0]["status"], "unchanged")
        item["source"]["repository"] = "unrelated/source"
        self.save_record(data)
        with self.assertRaisesRegex(ValueError, "must match guidance_source.repository"):
            load_adoptions(self.record)

    def test_adoption_survives_rename(self):
        self.init_git()
        old = "modules/pafc.md"
        new = "modules/prior-art-first-collaboration.md"
        self.write_source(old, "Original guidance.")
        effective = self.commit("Adopt legacy guidance")
        self.git("mv", old, new)
        path = self.write_source(new, "Updated guidance.", version="0.2.0")
        path.write_text(path.read_text(encoding="utf-8").replace("---\n", "---\nid: pafc\n", 1), encoding="utf-8")
        self.commit("Rename guidance")
        self.save_record(self.record_data(self.adoption(old, effective)))
        row = check_adoptions(self.record, self.repo, include_review=True)["adoptions"][0]
        self.assertEqual(row["status"], "different")
        self.assertEqual(row["canonical_revision"]["path"], new)
        self.assertIn("Updated guidance.", row["diff"])
        self.assertEqual(row["path"], old)

    def test_reports_a_missing_canonical_branch(self):
        self.init_git()
        path = "modules/example.md"
        self.write_source(path, "Guidance.")
        effective = self.commit("Adopt guidance")
        record = self.record_data(self.adoption(path, effective))
        record["guidance_source"]["canonical_branch"] = "missing"
        self.save_record(record)
        with self.assertRaisesRegex(ValueError, "Cannot resolve local canonical branch"):
            check_adoptions(self.record, self.repo)
