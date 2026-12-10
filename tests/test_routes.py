import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask  # noqa: E402
from app.routes import main  # noqa: E402


class RouteTests(unittest.TestCase):
    def setUp(self):
        app = Flask(__name__)
        app.register_blueprint(main)
        self.client = app.test_client()

    def test_health_endpoint_returns_ok_and_models(self):
        with mock.patch("app.routes.available_models", return_value=["qwen2.5:7b", "qwen2.5:3b"]):
            response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok", "models": ["qwen2.5:7b", "qwen2.5:3b"]})

    def test_review_and_quality_endpoints(self):
        sample = "Moreover, we utilize simple tools. Short sentence."
        review_resp = self.client.post("/api/review", json={"text": sample})
        self.assertEqual(review_resp.status_code, 200)
        self.assertTrue(len(review_resp.get_json()["findings"]) > 0)

        quality_resp = self.client.post("/api/quality", json={"text": sample})
        self.assertEqual(quality_resp.status_code, 200)
        payload = quality_resp.get_json()
        self.assertIn("metrics", payload)
        self.assertIn("findings", payload)

    def test_alternatives_rejects_empty_sentence(self):
        response = self.client.post("/api/alternatives", json={"sentence": "   "})
        self.assertEqual(response.status_code, 400)

    def test_history_item_returns_404_when_missing(self):
        connection = mock.MagicMock()
        connection.__enter__.return_value = connection
        connection.execute.return_value.fetchone.return_value = None
        with mock.patch("app.routes.get_db", return_value=connection):
            response = self.client.get("/api/history/9999")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
