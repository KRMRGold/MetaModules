import tempfile
import unittest
from pathlib import Path

from scripts.validate_repository import validate_repository


class RepositoryValidationTests(unittest.TestCase):
    def write_fixture(self, root: Path, *, module_type="foundational", link="target-v0.1.0.md", related=None):
        module_dir = root / "modules"
        module_dir.mkdir(parents=True, exist_ok=True)
        (root / "README.md").write_text("# Test\n", encoding="utf-8")
        (module_dir / "target-v0.1.0.md").write_text(
            "---\n"
            'id: target-v0.1.0\n'
            'name: "Target"\n'
            'type: "specialized"\n'
            'version: "0.1.0"\n'
            'purpose: "A test target."\n'
            'use_when: "When testing links."\n'
            "---\n\n# Target\n",
            encoding="utf-8",
        )
        (module_dir / "example-v0.1.0.md").write_text(
            "---\n"
            'id: example-v0.1.0\n'
            'name: "Example"\n'
            f'type: "{module_type}"\n'
            'version: "0.1.0"\n'
            'purpose: "A test module."\n'
            'use_when: "When testing."\n'
            + (f"related: [{related}]\n" if related is not None else "")
            + "---\n\n"
            + f"[Entry]({link})\n",
            encoding="utf-8",
        )

    def test_front_matter_allows_leading_blank_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            example = root / "modules" / "example-v0.1.0.md"
            example.write_text("\n\n" + example.read_text(encoding="utf-8"), encoding="utf-8")
            self.assertEqual(validate_repository(root), [])

    def test_consolidated_reference_snapshot_links_are_not_checked_as_source_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            (root / "Meta-Modules-Complete-Reference.md").write_text(
                "[Embedded source link](modules/not-present.md)\n", encoding="utf-8"
            )
            self.assertEqual(validate_repository(root), [])

    def test_missing_explicit_id_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            path = root / "modules" / "example-v0.1.0.md"
            path.write_text(path.read_text(encoding="utf-8").replace("id: example-v0.1.0\n", ""), encoding="utf-8")
            self.assertTrue(any("missing required fields: id" in e for e in validate_repository(root)))

    def test_corrupt_markdown_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            for path in ("README.md", "modules/example-v0.1.0.md", "Meta-Modules-Complete-Reference.md"):
                target = root / path
                original = target.read_bytes() if target.exists() else None
                for content, message in ((b"# Mixed\x00 encoding", "contains NUL characters"), (b"# Invalid\xff", "invalid UTF-8")):
                    with self.subTest(path=path, message=message):
                        target.write_bytes(content)
                        self.assertIn(f"{path}: {message}", validate_repository(root))
                if original is None:
                    target.unlink()
                else:
                    target.write_bytes(original)
            self.assertEqual(validate_repository(root), [])

    def test_valid_repository_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            self.assertEqual(validate_repository(root), [])

    def test_stable_document_filename_is_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root, link="target.md")
            (root / "modules" / "target-v0.1.0.md").rename(root / "modules" / "target.md")
            (root / "modules" / "example-v0.1.0.md").rename(root / "modules" / "example.md")
            self.assertEqual(validate_repository(root), [])

    def test_invalid_metadata_type_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root, module_type="mystery")
            errors = validate_repository(root)
            self.assertTrue(any("unsupported type" in error for error in errors), errors)

    def test_non_semver_version_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            example = root / "modules" / "example-v0.1.0.md"
            example.write_text(example.read_text(encoding="utf-8").replace('version: "0.1.0"', 'version: "0.1"'), encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("MAJOR.MINOR.PATCH SemVer" in error for error in errors), errors)

    def test_filename_and_front_matter_versions_must_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            example = root / "modules" / "example-v0.1.0.md"
            renamed = root / "modules" / "example-v0.2.0.md"
            example.rename(renamed)
            errors = validate_repository(root)
            self.assertTrue(any("filename version" in error for error in errors), errors)

    def test_related_filename_stem_must_match_exact_case(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root, related="Target-v0.1.0")
            errors = validate_repository(root)
            self.assertTrue(any("exact, case-sensitive Markdown filename stem" in error for error in errors), errors)

    def test_related_filename_stem_accepts_exact_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root, related="target-v0.1.0")
            self.assertEqual(validate_repository(root), [])

    def test_roadmap_links_are_checked_without_module_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            (root / "roadmaps").mkdir()
            roadmap = root / "roadmaps" / "planning.md"
            roadmap.write_text(
                "[Existing](../README.md) and [Missing](../missing.md)",
                encoding="utf-8",
            )
            self.assertEqual(
                validate_repository(root),
                ["roadmaps/planning.md: broken local link '../missing.md'"],
            )

    def test_alias_collision_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            path = root / "modules" / "example-v0.1.0.md"
            path.write_text(path.read_text(encoding="utf-8").replace("---\n", "---\naliases: [target-v0.1.0]\n", 1), encoding="utf-8")
            self.assertTrue(any("conflicting alias" in e for e in validate_repository(root)))

    def test_folder_metadata_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root)
            path = root / "modules" / "_meta.yml"
            path.write_text("id: folder-modules\nname: Modules\ndescription: Guidance\n", encoding="utf-8")
            self.assertEqual(validate_repository(root), [])
            (root / "_meta.yml").write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
            self.assertTrue(any("duplicate folder identifier" in e for e in validate_repository(root)))
            path.write_text("id: incomplete\n", encoding="utf-8")
            self.assertTrue(any("invalid folder metadata" in e for e in validate_repository(root)))

    def test_broken_local_link_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_fixture(root, link="missing-v0.1.0.md")
            errors = validate_repository(root)
            self.assertTrue(any("broken local link" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
