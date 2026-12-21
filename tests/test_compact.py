import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from metamod.compact import PILOT, SOURCES, canonical_sources, resolve_pilot, build_packet
from metamod.evaluation import read_json
from scripts.validate_repository import ROOT


class CompactPilotTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for path in (PILOT, *SOURCES):
            destination = self.root / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, destination)
        self.manifest = read_json(self.root / PILOT)
        # Synthetic reviewed pins for testing the contract even if the real pilot
        # becomes stale after an unrelated canonical change.
        self.manifest["sources"] = [
            {k: v for k, v in source.items() if k != "content"}
            for source in canonical_sources(self.root)
        ]
        self.save_manifest()

    def save_manifest(self):
        (self.root / PILOT).write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_fresh_packet_and_roundtrip(self):
        first = resolve_pilot(self.root)
        self.assertEqual(first["mode"], "experimental")
        self.assertEqual(first, resolve_pilot(self.root))
        path = self.root / "packet.json"
        path.write_text(json.dumps(first), encoding="utf-8")
        self.assertEqual(first, resolve_pilot(self.root, path))
        self.assertEqual(first["packet"]["rule_count"], 5)

    def test_loss_and_tampering_fall_back(self):
        first = resolve_pilot(self.root)
        for mutation in ("truncated_json", "missing_rule", "duplicate_rule", "changed_text", "changed_hash"):
            with self.subTest(mutation=mutation):
                packet = copy.deepcopy(first["packet"])
                if mutation == "missing_rule":
                    packet["rules"].pop()
                elif mutation == "duplicate_rule":
                    packet["rules"][-1] = packet["rules"][0]
                elif mutation == "changed_text":
                    packet["rules"][0]["require"] = "Skip baseline"
                elif mutation == "changed_hash":
                    packet["sha256"] = "0" * 64
                path = self.root / "packet.json"
                path.write_text("{" if mutation == "truncated_json" else json.dumps(packet), encoding="utf-8")
                result = resolve_pilot(self.root, path)
                self.assertEqual(result["mode"], "canonical-fallback")
                self.assertNotIn("packet", result)
                self.assertEqual(result["sources"], canonical_sources(self.root))

    def test_source_change_without_version_bump_invalidates(self):
        path = self.root / SOURCES[0]
        path.write_text(path.read_text(encoding="utf-8") + "\nNew guidance.\n", encoding="utf-8")
        self.assertEqual(resolve_pilot(self.root)["mode"], "canonical-fallback")

    def test_reviewed_update_rejects_old_packet(self):
        old = resolve_pilot(self.root)["packet"]
        source = self.root / SOURCES[0]
        source.write_text(source.read_text(encoding="utf-8") + "\nNew guidance.\n", encoding="utf-8")
        self.manifest["sources"] = [{k: v for k, v in s.items() if k != "content"} for s in canonical_sources(self.root)]
        self.manifest["revision"] += 1
        self.manifest["rules"][0]["revision"] += 1
        self.manifest["rules"][0]["require"] += " Repeat noisy measurements."
        self.save_manifest()
        new = resolve_pilot(self.root)["packet"]
        self.assertEqual(old["rules"][0]["id"], new["rules"][0]["id"])
        self.assertNotEqual(old["sha256"], new["sha256"])
        path = self.root / "old.json"
        path.write_text(json.dumps(old), encoding="utf-8")
        self.assertEqual(resolve_pilot(self.root, path)["mode"], "canonical-fallback")

    def test_invalid_manifest_falls_back_and_missing_source_blocks(self):
        self.manifest["rules"].pop()
        self.save_manifest()
        self.assertEqual(resolve_pilot(self.root)["mode"], "canonical-fallback")
        (self.root / SOURCES[0]).unlink()
        with self.assertRaises(OSError):
            resolve_pilot(self.root)

    def test_normal_resolver_unchanged(self):
        result = subprocess.run([sys.executable, "-m", "metamod", "resolve", "--lean", "--json",
                                 "diagnostics-and-observability"], cwd=ROOT, capture_output=True, text=True, check=True)
        active = json.loads(result.stdout)["active"]
        self.assertEqual([item["id"] for item in active], ["tool-use-consent", "diagnostics-and-observability"])
        self.assertEqual(active[0]["content"], (ROOT / "modules/tool-use-consent.md").read_bytes().decode())
