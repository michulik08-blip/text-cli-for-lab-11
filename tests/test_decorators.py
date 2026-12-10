import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from textcli.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls_for_truely_counter(self):
        @count_calls
        def greet(name):
            return f"Привет, {name}!"

        greet("Мир")
        greet("Python")
        self.assertEqual(greet.call_count, 2)

    def test_log_calls_checking_correct_results(self):
        @log_calls
        def add(a, b):
            return a + b

        with self.assertLogs("textcli", level="DEBUG") as log:
            result = add(2, 3)

        self.assertEqual(result, 5)
        self.assertIn("add", log.output[0])
        self.assertIn("Результат: 5", log.output[1])

    def test_retry_succeeds_after_failures(self):
        calls = []

        @retry(times=3)
        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise ValueError("fail")
            return "ok"

        with redirect_stdout(io.StringIO()):
            self.assertEqual(flaky(), "ok")
        self.assertEqual(len(calls), 3)

    def test_retry_raises_when_always_fails(self):
        @retry(times=2)
        def broken():
            raise ValueError("fail")

        with redirect_stdout(io.StringIO()):
            with self.assertRaises(ValueError):
                broken()


if __name__ == "__main__":
    unittest.main()