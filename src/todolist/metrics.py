from django.http import HttpResponse
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest


REQUEST_COUNT = Counter(
    "http_requests",
    "Total HTTP requests by method.",
    ["method"],
)


class PrometheusRequestCountMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method in ("GET", "POST"):
            REQUEST_COUNT.labels(method=request.method).inc()
        return self.get_response(request)


def metrics(request):
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)
