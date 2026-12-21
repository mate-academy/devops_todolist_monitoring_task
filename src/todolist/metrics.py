"""Prometheus metrics for the todo list application.

Exposes a counter of HTTP requests labelled by method. Prometheus client
publishes it as:

    http_requests_total{method="GET"}    - number of requests seen
    http_requests_created{method="GET"}  - unix time the counter was created

so the "created" series tells us when the application (re)started.
"""
from django.http import HttpResponse
from django.views.decorators.http import require_GET
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

HTTP_REQUESTS = Counter(
    "http_requests_total",
    "Total number of HTTP requests handled by the application.",
    ["method"],
)

# Create the GET and POST series up front so both are exported (with value 0)
# from the very first scrape, even before the first POST request arrives.
for _method in ("GET", "POST"):
    HTTP_REQUESTS.labels(method=_method)


class RequestCountMiddleware:
    """Count every incoming request by HTTP method."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        HTTP_REQUESTS.labels(method=request.method).inc()
        return self.get_response(request)


@require_GET
def metrics(request):
    """Expose all registered metrics in the Prometheus text format."""
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)
