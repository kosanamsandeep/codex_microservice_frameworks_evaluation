import time
from shared.domain.logic import compute_work
from shared.domain.models import WorkRequest, WorkResult


class WorkService:
    def execute(self, request: WorkRequest) -> WorkResult:
        start = time.perf_counter()
        checksum, digest = compute_work(request.input_text, request.iterations)
        duration_ms = (time.perf_counter() - start) * 1000.0
        return WorkResult(
            input_text=request.input_text,
            iterations=request.iterations,
            checksum=checksum,
            digest=digest,
            duration_ms=duration_ms,
        )
