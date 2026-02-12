from typing import Any, Dict, Tuple

from shared.config import DEFAULT_ITERATIONS, MAX_ITERATIONS, MIN_ITERATIONS
from shared.domain.models import WorkRequest, WorkResult


class ValidationError(ValueError):
    pass


def parse_request(payload: Dict[str, Any]) -> WorkRequest:
    if not isinstance(payload, dict):
        raise ValidationError("Payload must be an object")

    input_text = payload.get("input", "")
    iterations = payload.get("iterations", DEFAULT_ITERATIONS)

    if not isinstance(input_text, str):
        raise ValidationError("'input' must be a string")

    if not isinstance(iterations, int):
        raise ValidationError("'iterations' must be an integer")

    if iterations < MIN_ITERATIONS or iterations > MAX_ITERATIONS:
        raise ValidationError(
            f"'iterations' must be between {MIN_ITERATIONS} and {MAX_ITERATIONS}"
        )

    return WorkRequest(input_text=input_text, iterations=iterations)


def result_to_dict(result: WorkResult) -> Dict[str, Any]:
    return {
        "input": result.input_text,
        "iterations": result.iterations,
        "checksum": result.checksum,
        "digest": result.digest,
        "duration_ms": result.duration_ms,
    }


def error_to_dict(message: str) -> Tuple[Dict[str, Any], int]:
    return {"error": message}, 400
