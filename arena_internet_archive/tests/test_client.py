import unittest
from unittest.mock import patch

from arena_internet_archive.client import InternetArchiveClient


class ClientTests(unittest.TestCase):
    def setUp(self):
        self.client = InternetArchiveClient()

    def test_search_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            self.client.search(" ")

    def test_metadata_rejects_unsafe_identifier(self):
        with self.assertRaises(ValueError):
            self.client.metadata("../private")

    def test_wayback_requires_absolute_http_url(self):
        with self.assertRaises(ValueError):
            self.client.wayback_lookup("example.com")

    def test_snapshot_url(self):
        self.assertEqual(
            self.client.snapshot_url("20200102030405", "https://example.com"),
            "https://web.archive.org/web/20200102030405/https://example.com",
        )

    @patch.object(InternetArchiveClient, "_get_json")
    def test_search_normalizes_result(self, get_json):
        get_json.return_value = {"response": {"numFound": 1, "docs": [{"identifier": "sample"}]}}
        result = self.client.search("title:sample")
        self.assertEqual(result["num_found"], 1)
        self.assertEqual(result["rows"][0]["identifier"], "sample")

    @patch.object(InternetArchiveClient, "_get_json")
    def test_wayback_maps_cdx_rows(self, get_json):
        get_json.return_value = [
            ["timestamp", "original", "statuscode", "mimetype"],
            ["20200102030405", "https://example.com", "200", "text/html"],
        ]
        result = self.client.wayback_lookup("https://example.com")
        self.assertEqual(result[0]["timestamp"], "20200102030405")


if __name__ == "__main__":
    unittest.main()
