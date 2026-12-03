import tempfile
import unittest
from pathlib import Path

from submitcheck import check_items, main


class SubmitCheckTests(unittest.TestCase):
    def test_all_required_items_exist(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / "main.py").write_text("print('hello')", encoding="utf-8")
            (folder / "report.pdf").write_text("demo", encoding="utf-8")
            results = check_items(folder, ["main.py", "report.pdf"])
            self.assertEqual(results, [("main.py", True), ("report.pdf", True)])

    def test_missing_item_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / "main.py").touch()
            results = check_items(folder, ["main.py", "report.pdf"])
            self.assertEqual(results, [("main.py", True), ("report.pdf", False)])

    def test_main_returns_one_when_item_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            code = main([temp, "--require", "missing.pdf"])
            self.assertEqual(code, 1)

    def test_main_returns_two_for_invalid_folder(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = str(Path(temp) / "not-a-folder")
            code = main([missing, "--require", "report.pdf"])
            self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
