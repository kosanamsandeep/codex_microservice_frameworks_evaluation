from shared.application.service import WorkService
from shared.domain.models import WorkRequest


def test_work_service_returns_duration():
    service = WorkService()
    result = service.execute(WorkRequest(input_text="hello", iterations=10))
    assert result.duration_ms >= 0.0
    assert result.iterations == 10
