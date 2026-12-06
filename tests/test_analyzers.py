import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli import Analyzer
from textcli.factories import create_replacer, create_prefix_adder


class TestAnalyzer(unittest.TestCase):
    def test_history_and_data(self):
        a = Analyzer("aa")
        a(create_replacer("a", "b"))
        a(create_prefix_adder(">"))
        self.assertEqual(a.history(), ["replacer", "prefix_adder"])
        self.assertEqual(a.data, ">bb")
        self.assertEqual(len(a), 3)

    def test_str_truncates_long_text(self):
        self.assertEqual(str(Analyzer("x" * 60)), "x" * 50 + "...")
        self.assertEqual(str(Analyzer("short")), "short")

    def test_stats(self):
        s = Analyzer("aa bb\ncc aa").stats()
        self.assertEqual(s["lines"], 2)
        self.assertEqual(s["words"], 4)
        self.assertEqual(s["unique_words"], 3)
        self.assertEqual(s["longest_word"], "aa")


if __name__ == "__main__":
    unittest.main()