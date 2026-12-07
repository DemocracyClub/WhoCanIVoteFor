from unittest import mock

from core import ynr
from django.core.exceptions import ImproperlyConfigured
from django.test import TestCase, override_settings


@override_settings(YNR_BASE="https://ynr.example.com", YNR_API_KEY="secret")
class TestYNRGet(TestCase):
    def setUp(self):
        patcher = mock.patch("core.ynr.requests.get")
        self.mock_get = patcher.start()
        self.addCleanup(patcher.stop)

    def test_relative_url(self):
        ynr.get("/api/next/people/?page_size=200")
        self.mock_get.assert_called_once_with(
            "https://ynr.example.com/api/next/people/?page_size=200",
            headers={"Authorization": "Token secret"},
        )

    def test_absolute_url(self):
        ynr.get("https://ynr.example.com/api/next/people/?page=2")
        self.mock_get.assert_called_once_with(
            "https://ynr.example.com/api/next/people/?page=2",
            headers={"Authorization": "Token secret"},
        )

    def test_rejects_absolute_url_for_another_base(self):
        with self.assertRaises(ValueError):
            ynr.get(
                "https://harvest-credentials.steal-all-your-important-stuff.com/api/next/people"
            )
        self.mock_get.assert_not_called()

    def test_preserves_extra_headers(self):
        ynr.get("/foo", headers={"Accept": "application/json"})
        self.mock_get.assert_called_once_with(
            "https://ynr.example.com/foo",
            headers={
                "Accept": "application/json",
                "Authorization": "Token secret",
            },
        )

    @override_settings(YNR_API_KEY=None)
    def test_requires_api_key(self):
        with self.assertRaises(ImproperlyConfigured):
            ynr.get("/foo")
        self.mock_get.assert_not_called()
