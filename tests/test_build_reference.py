import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scripts.build_reference import REFERENCE, QUICK_REFERENCE, main, render_reference, render_quick_reference


class BuildReferenceTests(unittest.TestCase):
    def test_freshness_detects_edited_and_added_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "BOOTSTRAP.md").write_text("# Bootstrap\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text("# Original\n", encoding="utf-8")
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--check"], root), 1)
                self.assertEqual(main([], root), 0)
                self.assertEqual(main(["--check"], root), 0)

                readme.write_text("# Changed\n", encoding="utf-8")
                self.assertEqual(main(["--check"], root), 1)
                self.assertEqual(main([], root), 0)

                kits = root / "instruction-kits"
                kits.mkdir()
                (kits / "example.md").write_text("# Example\n", encoding="utf-8")
                self.assertEqual(main(["--check"], root), 1)
                self.assertEqual(main([], root), 0)
                self.assertEqual(main(["--check"], root), 0)

            reference = (root / REFERENCE).read_text(encoding="utf-8")
            self.assertIn("**Total sources (3)**", reference)
            self.assertIn("<!-- BEGIN SOURCE: instruction-kits/example.md -->", reference)
            self.assertIn("# Changed", reference)
            self.assertIn("<!-- BEGIN SOURCE: BOOTSTRAP.md -->", reference)

    def test_reference_is_identical_with_windows_and_unix_line_endings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "BOOTSTRAP.md").write_text("# Bootstrap\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_bytes(b"# Example\r\n\r\nText.\r\n")
            windows = render_reference(root)
            readme.write_bytes(b"# Example\n\nText.\n")
            self.assertEqual(render_reference(root), windows)

    def test_corrupt_source_does_not_overwrite_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "BOOTSTRAP.md").write_text("# Bootstrap\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text("# Valid source\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main([], root), 0)
            original = {name: (root / name).read_bytes() for name in (REFERENCE, QUICK_REFERENCE)}
            for content, message in ((b"# Mixed\x00 encoding", "NUL"), (b"# Invalid\xff", "UTF-8")):
                with self.subTest(message=message):
                    readme.write_bytes(content)
                    output = io.StringIO()
                    with redirect_stdout(output):
                        self.assertEqual(main([], root), 1)
                        self.assertEqual(main(["--check"], root), 1)
                    self.assertIn("README.md", output.getvalue())
                    self.assertIn(message, output.getvalue())
                    for name, expected in original.items():
                        self.assertEqual((root / name).read_bytes(), expected)

    def test_quick_reference_tracks_metadata_and_missing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "BOOTSTRAP.md").write_text("# Bootstrap\n", encoding="utf-8")
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            modules = root / "modules"
            modules.mkdir()
            module = modules / "example.md"
            module.write_text("---\nname: example\ntype: specialized\nversion: '0.1.0'\npurpose: Example purpose\nuse_when: Example task\n---\nPrivate body\n", encoding="utf-8")
            self.assertEqual(main([], root), 0)
            quick = render_quick_reference(root)
            self.assertIn("Example purpose", quick)
            self.assertIn("(README.md)", quick)
            self.assertIn("(BOOTSTRAP.md)", quick)
            self.assertNotIn("github.com/", quick)
            self.assertIn("canonical repository supplied by the user", quick)
            self.assertIn("(modules/example.md)", quick)
            self.assertNotIn("Private body", quick)
            (root / QUICK_REFERENCE).unlink()
            self.assertEqual(main(["--check"], root), 1)
            self.assertEqual(main([], root), 0)
            module.unlink()
            self.assertEqual(main(["--check"], root), 1)
            self.assertNotIn("(modules/example.md)", render_quick_reference(root))
