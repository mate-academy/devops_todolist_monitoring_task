import re

from django.test import SimpleTestCase


class MetricsTests(SimpleTestCase):
    def get_count(self, content, method):
        match = re.search(
            rb'http_requests_total\{method="' + method.encode() + rb'"\} ([0-9.]+)',
            content,
        )
        return float(match.group(1)) if match else 0

    def test_metrics_counts_get_and_post_requests(self):
        before = self.client.get("/metrics").content

        self.client.get("/not-found")
        after_get = self.client.get("/metrics").content
        self.assertEqual(
            self.get_count(after_get, "GET"),
            self.get_count(before, "GET") + 2,
        )

        self.client.post("/not-found")
        after_post = self.client.get("/metrics").content
        self.assertEqual(
            self.get_count(after_post, "POST"),
            self.get_count(before, "POST") + 1,
        )

    def test_metrics_is_prometheus_compatible_at_root_path(self):
        response = self.client.get("/metrics")

        self.assertEqual(response.status_code, 200)
        self.assertIn("version=0.0.4", response["Content-Type"])
        self.assertIn(b"# TYPE http_requests_total counter", response.content)
