"""Tests for the smoke-detector review entry."""

import tempfile
import unittest
from pathlib import Path

import main


class EntryTest(unittest.TestCase):
    def test_entry_fits_gate(self) -> None:
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 180)
        self.assertTrue(main.ENTRY.strip())
        self.assertNotIn("\n", main.ENTRY)

    def test_entry_is_detector_review(self) -> None:
        lowered = main.ENTRY.lower()
        self.assertIn("one star", lowered)
        self.assertIn("ceiling", lowered)
        self.assertIn("tea towel", lowered)

    def test_main_writes_exact_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "nested" / "entry.txt"
            main.main(output)
            self.assertEqual(output.read_text(encoding="utf-8"), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
