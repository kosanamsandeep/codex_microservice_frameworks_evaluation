import time
from typing import Any, Dict

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from shared.adapters.http import ValidationError, parse_request, result_to_dict
from shared.application.service import WorkService
from shared.metrics import record_request

SERVICE_NAME = "fastapi"

app = FastAPI()
service = WorkService()


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    record_request(SERVICE_NAME, request.method, request.url.path, response.status_code, duration)
    return response


@app.get("/health")
async def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/work")
async def work(request: Request) -> Response:
    payload: Dict[str, Any] = {}
    try:
        payload = await request.json()
    except Exception:
        payload = {}

    try:
        work_request = parse_request(payload)
    except ValidationError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)

    result = service.execute(work_request)
    return JSONResponse(result_to_dict(result))


@app.get("/metrics")
async def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
