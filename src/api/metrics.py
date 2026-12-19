from prometheus_client import Counter

HTTP_REQUESTS = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method"]
)

HTTP_REQUESTS.labels(method="GET")
HTTP_REQUESTS.labels(method="POST")