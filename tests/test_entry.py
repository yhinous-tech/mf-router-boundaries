import os
import subprocess
import sys
import tempfile
import unittest

LINE = "I gave you ninety-nine percent; the last one is where I keep my boundaries."
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(ROOT, "main.py")


class TestEntry(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.out_dir = self._tmp.name
        self.entry = os.path.join(self.out_dir, "entry.txt")

    def tearDown(self):
        self._tmp.cleanup()

    def run_main(self):
        env = os.environ.copy()
        env["MAKEFUN_OUTPUT_DIR"] = self.out_dir
        return subprocess.run(
            [sys.executable, MAIN],
            env=env,
            capture_output=True,
            text=True,
        )

    def read_entry(self):
        with open(self.entry, "r", encoding="utf-8", newline="") as f:
            return f.read()

    def test_writes_exact_line_with_single_newline(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")
        self.assertEqual(self.read_entry(), LINE + "\n")

    def test_line_at_most_180_characters(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertLessEqual(len(LINE), 180)
        self.assertLessEqual(len(self.read_entry().rstrip("\n")), 180)

    def test_second_run_overwrites_cleanly(self):
        first = self.run_main()
        self.assertEqual(first.returncode, 0, first.stderr)
        with open(self.entry, "w", encoding="utf-8", newline="") as f:
            f.write("stale content\n")
        second = self.run_main()
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(self.read_entry(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
