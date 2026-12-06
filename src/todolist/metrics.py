from django.http import HttpResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST


HTTP_REQUESTS = Counter(
    "http_requests",
    "Total HTTP requests",
    ["method"]
)

HTTP_REQUESTS.labels(method="GET")
HTTP_REQUESTS.labels(method="POST")


def metrics(request):
    return HttpResponse(
        generate_latest(),
        content_type=CONTENT_TYPE_LATEST
    )