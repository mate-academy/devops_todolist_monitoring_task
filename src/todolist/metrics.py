from django.http import HttpResponse
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

# Exposed as django_http_requests_total and django_http_requests_created
HTTP_REQUESTS = Counter(
    "django_http_requests",
    "Total number of HTTP requests by method",
    ["method"],
)

# Create both series at startup so they are visible before the first request
for _method in ("GET", "POST"):
    HTTP_REQUESTS.labels(method=_method)


class PrometheusMetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method in ("GET", "POST"):
            HTTP_REQUESTS.labels(method=request.method).inc()
        return self.get_response(request)


def metrics(request):
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)