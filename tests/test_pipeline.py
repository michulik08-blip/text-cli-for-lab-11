import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli import TextProcessor
from textcli.factories import create_replacer, create_prefix_adder


class TestProcessor(unittest.TestCase):
    def setUp(self):
        self.p = TextProcessor([create_replacer("a", "b"), create_prefix_adder(">")])

    def test_process_order(self):
        self.assertEqual(self.p.process("aa"), ">bb")

    def test_len_and_iter(self):
        self.assertEqual(len(self.p), 2)
        self.assertEqual(len(list(self.p)), 2)

    def test_on_step_called_for_each_transformer(self):
        steps = []
        self.p.process("aa", on_step=lambda t, text: steps.append(text))
        self.assertEqual(steps, ["bb", ">bb"])


if __name__ == "__main__":
    unittest.main()