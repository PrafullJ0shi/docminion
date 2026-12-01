import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from tools import list_docs, read_doc  # noqa: E402


class ToolTests(unittest.TestCase):
    def test_lists_the_three_knowledge_files(self):
        names = list_docs().splitlines()
        self.assertEqual(names, ["providers.md", "setup.md", "workflow.md"])

    def test_reads_a_known_file_and_rejects_path_escape(self):
        text = read_doc("setup.md")
        self.assertIn("requirements.txt", text)
        self.assertIn("echo", text)
        with self.assertRaises(ValueError):
            read_doc("../setup.md")
        with self.assertRaises(ValueError):
            read_doc("setup.txt")
        with self.assertRaises(FileNotFoundError):
            read_doc("missing.md")


if __name__ == "__main__":
    unittest.main()
