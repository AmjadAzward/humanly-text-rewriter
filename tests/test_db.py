import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import db  # noqa: E402


class DatabaseTests(unittest.TestCase):
    def test_init_db_creates_rewrites_table_and_roundtrips_rows(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            test_db = Path(tmpdir) / "test_rewriter.db"
            with mock.patch.object(db, "DB_PATH", test_db):
                db.init_db()
                with db.get_db() as conn:
                    conn.execute(
                        "INSERT INTO rewrites (original_text, rewritten_text, tone, strength, previous_text) "
                        "VALUES (?, ?, ?, ?, ?)",
                        ("Orig", "Rewritten", "Natural", "Light", "Prev"),
                    )
                    conn.commit()
                    row = conn.execute("SELECT * FROM rewrites").fetchone()
                self.assertIsNotNone(row)
                self.assertEqual(row["original_text"], "Orig")
                self.assertEqual(row["rewritten_text"], "Rewritten")
                self.assertEqual(row["tone"], "Natural")
                self.assertEqual(row["strength"], "Light")


if __name__ == "__main__":
    unittest.main()
