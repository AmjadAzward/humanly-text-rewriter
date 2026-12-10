import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app as app_pkg  # noqa: E402


class AppFactoryTests(unittest.TestCase):
    def test_create_app_registers_main_blueprint_and_defaults(self):
        with mock.patch.object(app_pkg, "init_db") as init_db_mock:
            flask_app = app_pkg.create_app()
        init_db_mock.assert_called_once()
        self.assertIn("main", flask_app.blueprints)
        self.assertEqual(flask_app.config["MAX_CONTENT_LENGTH"], 2 * 1024 * 1024)
        self.assertTrue(flask_app.config["SECRET_KEY"])


if __name__ == "__main__":
    unittest.main()
