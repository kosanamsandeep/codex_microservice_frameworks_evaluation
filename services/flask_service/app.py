import time
from typing import Any, Dict

from flask import Flask, jsonify, request, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from shared.adapters.http import ValidationError, parse_request, result_to_dict
from shared.application.service import WorkService
from shared.metrics import record_request

SERVICE_NAME = "flask"

app = Flask(__name__)
service = WorkService()


@app.before_request
def start_timer() -> None:
    request._start_time = time.perf_counter()


@app.after_request
def record_metrics(response: Response) -> Response:
    start = getattr(request, "_start_time", None)
    if start is not None:
        duration = time.perf_counter() - start
        record_request(SERVICE_NAME, request.method, request.path, response.status_code, duration)
    return response


@app.get("/health")
def health() -> Response:
    return jsonify({"status": "ok"})


@app.post("/work")
def work() -> Response:
    payload: Dict[str, Any] = request.get_json(silent=True) or {}
    try:
        work_request = parse_request(payload)
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    result = service.execute(work_request)
    return jsonify(result_to_dict(result))


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
