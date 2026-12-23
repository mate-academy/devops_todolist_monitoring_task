from prometheus_client import Counter

REQUESTS_TOTAL = Counter(
  "http_requests_total",
  "Total number of HTTP requests",
  ["method"],
)

class RequestMetricsMiddleware:
  def __init__(self, get_response):
    self.get_response = get_response

  def __call__(self, request):
    REQUESTS_TOTAL.labels(method=request.method).inc()

    response = self.get_response(request)
    return response
