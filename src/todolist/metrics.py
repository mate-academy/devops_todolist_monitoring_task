from prometheus_client import Counter
from django.http import HttpResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

http_requests_total = Counter(
    "http_requests_total",
    "How much HTTP-requests",
    ["method"],
)

class MetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method in ("GET", "POST"):
            http_requests_total.labels(method=request.method).inc()
        response = self.get_response(request)
        return response


def metrics_view(request):
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)