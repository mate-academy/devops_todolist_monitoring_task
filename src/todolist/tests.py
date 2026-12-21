from django.test import SimpleTestCase


def _counter_value(body, method):
    prefix = 'http_requests_total{method="%s"} ' % method
    for line in body.splitlines():
        if line.startswith(prefix):
            return float(line[len(prefix):])
    raise AssertionError("%s not found in /metrics output" % prefix)


class MetricsTests(SimpleTestCase):
    def test_metrics_endpoint_format(self):
        response = self.client.get("/metrics")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response["Content-Type"].startswith("text/plain"))
        body = response.content.decode()
        self.assertIn("# TYPE http_requests_total counter", body)
        self.assertIn('http_requests_created{method="GET"}', body)

    def test_counts_get_and_post_requests(self):
        before = self.client.get("/metrics").content.decode()
        get_before = _counter_value(before, "GET")
        post_before = _counter_value(before, "POST")

        self.client.get("/metrics")
        self.client.post("/metrics")  # 405 is fine, it is still a POST request

        after = self.client.get("/metrics").content.decode()
        # +1 for the extra GET, +1 for the "after" GET itself
        self.assertEqual(_counter_value(after, "GET"), get_before + 2)
        self.assertEqual(_counter_value(after, "POST"), post_before + 1)
