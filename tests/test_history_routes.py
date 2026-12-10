import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask  # noqa: E402
from app.routes import main  # noqa: E402


class HistoryAndExportRouteTests(unittest.TestCase):
    def setUp(self):
        app = Flask(__name__)
        app.register_blueprint(main)
        self.client = app.test_client()

    def test_list_history_returns_items(self):
        connection = mock.MagicMock()
        connection.__enter__.return_value = connection
        connection.execute.return_value.fetchall.return_value = [
            {"id": 1, "original_text": "Old", "rewritten_text": "New", "tone": "Natural",
             "strength": "Light", "created_at": "2026-01-01"}
        ]
        with mock.patch("app.routes.get_db", return_value=connection):
            response = self.client.get("/api/history")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["items"]), 1)

    def test_delete_history_endpoints_return_success(self):
        connection = mock.MagicMock()
        connection.__enter__.return_value = connection
        with mock.patch("app.routes.get_db", return_value=connection):
            single = self.client.delete("/api/history/5")
            cleared = self.client.delete("/api/history")
        self.assertEqual(single.status_code, 200)
        self.assertEqual(single.get_json(), {"success": True})
        self.assertEqual(cleared.status_code, 200)
        self.assertEqual(cleared.get_json(), {"success": True})

    def test_export_text_returns_attachment_or_404(self):
        connection = mock.MagicMock()
        connection.__enter__.return_value = connection
        connection.execute.return_value.fetchone.return_value = {"rewritten_text": "Polished text."}
        with mock.patch("app.routes.get_db", return_value=connection):
            ok_resp = self.client.get("/api/export/3.txt")
        self.assertEqual(ok_resp.status_code, 200)
        self.assertEqual(ok_resp.get_data(as_text=True), "Polished text.")
        self.assertIn("attachment; filename=rewrite-3.txt", ok_resp.headers["Content-Disposition"])

        connection.execute.return_value.fetchone.return_value = None
        with mock.patch("app.routes.get_db", return_value=connection):
            missing_resp = self.client.get("/api/export/99.txt")
        self.assertEqual(missing_resp.status_code, 404)


if __name__ == "__main__":
    unittest.main()
