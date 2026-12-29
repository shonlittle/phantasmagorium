import json
import unittest
from pathlib import Path
from engine import select, simulate


class TestSelection(unittest.TestCase):
    def setUp(self):
        self.shots = json.loads(Path(__file__).with_name("demo.json").read_text())["shots"]

    def test_revision(self):
        shot = select(self.shots, 150, simulate)["shots"][0]
        self.assertIn("handle", shot["takes"][1]["prompt"])
        self.assertEqual(shot["selected"], "b.mp4")
        self.assertFalse(shot["review"])

    def test_exhausted(self):
        result = select(self.shots, 175, simulate)
        self.assertEqual(result["estimated_cents"], 150)
        self.assertTrue(result["shots"][1]["review"])

    def test_no_calls(self):
        self.assertIsNone(select(self.shots, 0, self.fail)["shots"][0]["selected"])

    def test_best_survives(self):
        self.shots[0]["fixtures"][1]["score"] = 40
        result = select(self.shots, 100, simulate, limit=2)
        self.assertEqual(result["shots"][0]["selected"], "a.mp4")

    def test_negative_price(self):
        self.shots[0]["cents"] = -1
        with self.assertRaises(ValueError):
            select(self.shots, 100, simulate)
