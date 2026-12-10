import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli.factories import (create_replacer, create_prefix_adder, create_word_filter, create_pipeline)


class TestFactories(unittest.TestCase):
    def test_replacer(self):
        self.assertEqual(create_replacer("Python", "C++")("Python rocks"), "C++ rocks")

    def test_prefix_adder(self):
        self.assertEqual(create_prefix_adder(">>> ")("a\nb"), ">>> a\n>>> b")

    def test_word_filter(self):
        self.assertEqual(create_word_filter(3)("a bb ccc\nxx yyyy"), "ccc\nyyyy")

    def test_pipeline(self):
        pipe = create_pipeline([create_replacer("a", "b"), create_prefix_adder(">")])
        self.assertEqual(pipe("aa"), ">bb")

    def test_word_filter_and_prefix_for_right_work(self):
        self.assertEqual(create_word_filter(3)(""), "")
        self.assertEqual(create_prefix_adder(">")(""), "")


if __name__ == "__main__":
    unittest.main()