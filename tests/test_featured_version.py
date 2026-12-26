import unittest
from unittest.mock import patch

from flask import Flask

from blueprints.featured import featured_bp
from blueprints.version import version_bp


class PublicCatalogTest(unittest.TestCase):
    def setUp(self):
        app = Flask(__name__)
        app.register_blueprint(featured_bp)
        app.register_blueprint(version_bp)
        self.client = app.test_client()

    def test_retired_endpoints_do_not_offer_a_catalog(self):
        for name in ("version", "manifest"):
            response = self.client.get("/api/pvzh-diy/v1/featured/" + name + ".json")
            self.assertEqual(response.status_code, 410)
            self.assertEqual(response.json["code"], "FEATURED_RETIRED")
            self.assertNotIn("works", response.json)
            self.assertNotIn("featured_version", response.json)

    def test_existing_version_aliases_keep_seven_fields(self):
        old = {"version": "v4.13.1", "version_code": 41301, "force_update": True,
               "download_url": "https://example.org", "update_title": "旧客户端", "update_log": "兼容", "release_date": "2026-10-03"}
        with patch("blueprints.version.load_json_file", return_value=old):
            for path in ("/version", "/api/version", "/version.txt"):
                result = self.client.get(path).json
                for key, value in old.items(): self.assertEqual(value, result[key])
                self.assertIsNone(result["minimum_supported_version"])
                self.assertIsNone(result["minimum_supported_version_code"])
