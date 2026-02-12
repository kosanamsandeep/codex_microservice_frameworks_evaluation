from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["service", "method", "path", "status"],
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["service", "method", "path"],
)


def record_request(service: str, method: str, path: str, status: int, duration_seconds: float) -> None:
    REQUEST_COUNT.labels(
        service=service,
        method=method,
        path=path,
        status=str(status),
    ).inc()
    REQUEST_LATENCY.labels(
        service=service,
        method=method,
        path=path,
    ).observe(duration_seconds)
