"""Local verification for the one-line entry (stdlib unittest only)."""

import os
import tempfile
import unittest
from pathlib import Path

import main


class TestEntry(unittest.TestCase):
    def test_gate_length_1_to_140(self):
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 140)

    def test_uses_at_least_70_percent_of_budget(self):
        self.assertGreaterEqual(len(main.ENTRY), 98)

    def test_single_line_not_blank(self):
        self.assertNotIn("\n", main.ENTRY)
        self.assertTrue(main.ENTRY.strip())

    def test_scene_number_and_punch_last(self):
        self.assertIn("7:38", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("window."))

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "entry.txt"
            os.environ["ENTRY_OUTPUT"] = str(target)
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUTPUT"]
            written = target.read_text(encoding="utf-8")
        self.assertEqual(written, main.ENTRY + "\n")
        self.assertEqual(len(written.strip()), len(main.ENTRY))


if __name__ == "__main__":
    unittest.main()
