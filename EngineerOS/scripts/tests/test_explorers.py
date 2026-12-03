import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from database_explorer import inspect


class ExplorerTests(unittest.TestCase):
    def test_schema_only(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.db"
            with sqlite3.connect(path) as conn:
                conn.execute("CREATE TABLE widgets (id INTEGER PRIMARY KEY, label TEXT)")
                conn.execute("INSERT INTO widgets VALUES (1, 'synthetic-value')")
            before = path.read_bytes()
            self.assertEqual(inspect(path, "list"), [("widgets", "table")])
            self.assertEqual(inspect(path, "describe", "widgets")[0][0], "id")
            with self.assertRaises(ValueError):
                inspect(path, "describe", "widgets; DROP TABLE widgets")
            with self.assertRaises(ValueError):
                inspect(path, "query")
            self.assertEqual(path.read_bytes(), before)

    def test_missing_database_not_created(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "missing.db"
            with self.assertRaises(FileNotFoundError):
                inspect(path, "list")
            self.assertFalse(path.exists())

    def test_document_scope(self):
        cmd = [sys.executable, str(SCRIPTS / "documentation_explorer.py")]
        listed = subprocess.run(cmd + ["list"], capture_output=True, text=True, check=True)
        self.assertIn("README.md", listed.stdout.splitlines())
        read = subprocess.run(cmd + ["read", "README.md"], capture_output=True, text=True, check=True)
        self.assertIn("README.md:1:", read.stdout)
        denied = subprocess.run(cmd + ["read", "../README.md"], capture_output=True)
        self.assertNotEqual(denied.returncode, 0)


if __name__ == "__main__":
    unittest.main()
