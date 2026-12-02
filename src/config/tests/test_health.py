from unittest.mock import patch

from django.test import TestCase


class HealthLiveTests(TestCase):
    def test_health_live_returns_200(self):
        response = self.client.get("/health/live/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"OK")


class HealthReadyTests(TestCase):
    @patch("config.health.cache.get", return_value="OK")
    @patch("config.health.cache.set")
    @patch("config.health.connection.ensure_connection")
    def test_health_ready_returns_200_when_dependencies_are_available(
        self, mock_database, mock_cache_set, mock_cache_get
    ):
        response = self.client.get("/health/ready/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ready")
        self.assertTrue(response.json()["checks"]["database"])
        self.assertTrue(response.json()["checks"]["cache"])

    @patch("config.health.cache.get", return_value="OK")
    @patch("config.health.cache.set")
    @patch(
        "config.health.connection.ensure_connection",
        side_effect=Exception("Database unavailable"),
    )
    def test_health_ready_returns_503_when_database_is_unavailable(
        self, mock_database, mock_cache_set, mock_cache_get
    ):
        response = self.client.get("/health/ready/")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json()["status"], "not_ready")
        self.assertFalse(response.json()["checks"]["database"])
        self.assertTrue(response.json()["checks"]["cache"])

    @patch(
        "config.health.cache.get",
        side_effect=Exception("Redis unavailable"),
    )
    @patch("config.health.cache.set")
    @patch("config.health.connection.ensure_connection")
    def test_health_ready_returns_503_when_cache_is_unavailable(
        self, mock_database, mock_cache_set, mock_cache_get
    ):
        response = self.client.get("/health/ready/")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json()["status"], "not_ready")
        self.assertTrue(response.json()["checks"]["database"])
        self.assertFalse(response.json()["checks"]["cache"])
