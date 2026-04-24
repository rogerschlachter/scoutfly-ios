import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "scoutfly-data.sample.json"
VALIDATOR = ROOT / "scripts" / "validate_data.py"


class ScoutflySampleDataTests(unittest.TestCase):
    def load_bundle(self):
        return json.loads(DATA.read_text(encoding="utf-8"))

    def test_sample_bundle_passes_validator(self):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), str(DATA)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertIn("VALID", result.stdout)

    def test_great_jagras_has_canonical_alias_and_break_rewards(self):
        bundle = self.load_bundle()
        great_jagras = next(monster for monster in bundle["monsters"] if monster["id"] == "great_jagras")
        self.assertIn("Great Jagras", great_jagras["aliases"])
        rewarded_parts = [part for part in great_jagras["parts"] if part["rewards"]]
        self.assertGreaterEqual(len(rewarded_parts), 2)
        self.assertTrue(any(part["id"] == "forelegs" for part in rewarded_parts))

    def test_material_ids_are_unique_per_part(self):
        bundle = self.load_bundle()
        for monster in bundle["monsters"]:
            for part in monster["parts"]:
                material_ids = [reward["materialId"] for reward in part["rewards"]]
                self.assertEqual(len(material_ids), len(set(material_ids)), f"duplicate material in {monster['id']}:{part['id']}")


if __name__ == "__main__":
    unittest.main()
