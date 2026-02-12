import json
import time
from typing import Any, Dict

import tornado.ioloop
import tornado.web
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from shared.adapters.http import ValidationError, parse_request, result_to_dict
from shared.application.service import WorkService
from shared.metrics import record_request

SERVICE_NAME = "tornado"

service = WorkService()


class BaseHandler(tornado.web.RequestHandler):
    def prepare(self) -> None:
        self._start_time = time.perf_counter()

    def on_finish(self) -> None:
        duration = time.perf_counter() - getattr(self, "_start_time", time.perf_counter())
        record_request(SERVICE_NAME, self.request.method, self.request.path, self.get_status(), duration)


class HealthHandler(BaseHandler):
    def get(self) -> None:
        self.write({"status": "ok"})


class WorkHandler(BaseHandler):
    def post(self) -> None:
        payload: Dict[str, Any] = {}
        try:
            if self.request.body:
                payload = json.loads(self.request.body.decode("utf-8"))
        except Exception:
            payload = {}

        try:
            work_request = parse_request(payload)
        except ValidationError as exc:
            self.set_status(400)
            self.write({"error": str(exc)})
            return

        result = service.execute(work_request)
        self.write(result_to_dict(result))


class MetricsHandler(BaseHandler):
    def get(self) -> None:
        self.set_header("Content-Type", CONTENT_TYPE_LATEST)
        self.write(generate_latest())


def make_app() -> tornado.web.Application:
    return tornado.web.Application(
        [
            (r"/health", HealthHandler),
            (r"/work", WorkHandler),
            (r"/metrics", MetricsHandler),
        ]
    )


if __name__ == "__main__":
    app = make_app()
    app.listen(8000)
    tornado.ioloop.IOLoop.current().start()
