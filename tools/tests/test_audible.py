"""Structural checks for the optional offline audible map."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "skills" / "audible"
CHECK = ROOT / "scripts" / "coverage.py"


class CoverageTest(unittest.TestCase):
    def setUp(self):
        doc = (ROOT / "references" / "coverage.md").read_text(encoding="utf-8")
        self.plan = json.loads(doc.split("```json")[1].split("```")[0])

    def review(self, code, raw=None):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "map.json"
            original = raw if raw is not None else json.dumps(self.plan)
            source.write_text(original, encoding="utf-8")
            result = subprocess.run([sys.executable, "-I", str(CHECK), source.name],
                                    cwd=directory, capture_output=True, text=True, timeout=8)
            self.assertEqual(source.read_text(encoding="utf-8"), original)
            self.assertEqual(list(Path(directory).iterdir()), [source])
            self.assertEqual(result.returncode, code, result.stdout + result.stderr)
            return result.stdout + result.stderr

    def test_reference_is_ordered(self):
        self.assertIn("binary → launcher → nightly", self.review(0))

    def test_hidden_consumer(self):
        del self.plan["plan"]["nightly"]
        self.assertIn("nightly uncovered", self.review(1))

    def test_held_dependency(self):
        self.plan["plan"]["binary"]["action"] = "hold"
        self.assertIn("launcher depends on held binary", self.review(1))

    def test_cycles(self):
        self.plan["consumers"]["nightly"].append("binary")
        self.review(0)
        self.plan["plan"]["binary"]["after"].append("nightly")
        self.assertIn("circular prerequisites", self.review(1))

    def test_conflicting_owners(self):
        self.assertIn("repeated key owner", self.review(2, '{"owner":"one","owner":"two"}'))

    def test_blank_owner_and_extra_work(self):
        self.plan["plan"]["nightly"]["owner"] = "TBD"
        self.plan["plan"]["unrelated"] = {}
        result = self.review(1)
        self.assertIn("missing owner", result)
        self.assertIn("outside impact", result)

    def test_uninspected_leaf(self):
        del self.plan["consumers"]["nightly"]
        self.assertIn("missing inventory", self.review(2))
