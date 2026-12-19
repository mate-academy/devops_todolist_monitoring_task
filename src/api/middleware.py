from .metrics import HTTP_REQUESTS


class MetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method in ("GET", "POST") and request.path != "/metrics":
            HTTP_REQUESTS.labels(method=request.method).inc()

        return self.get_response(request)