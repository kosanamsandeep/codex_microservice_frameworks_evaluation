import json
import time
from typing import Any, Dict

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.routing import Route
from starlette.middleware.base import BaseHTTPMiddleware
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from shared.adapters.http import ValidationError, parse_request, result_to_dict
from shared.application.service import WorkService
from shared.metrics import record_request

SERVICE_NAME = "starlette"

service = WorkService()


class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        duration = time.perf_counter() - start
        record_request(SERVICE_NAME, request.method, request.url.path, response.status_code, duration)
        return response


async def health(request: Request) -> Response:
    return JSONResponse({"status": "ok"})


async def work(request: Request) -> Response:
    payload: Dict[str, Any] = {}
    try:
        body = await request.body()
        if body:
            payload = json.loads(body.decode("utf-8"))
    except Exception:
        payload = {}

    try:
        work_request = parse_request(payload)
    except ValidationError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)

    result = service.execute(work_request)
    return JSONResponse(result_to_dict(result))


async def metrics(request: Request) -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


routes = [
    Route("/health", health, methods=["GET"]),
    Route("/work", work, methods=["POST"]),
    Route("/metrics", metrics, methods=["GET"]),
]

app = Starlette(routes=routes)
app.add_middleware(MetricsMiddleware)
