from dataclasses import dataclass


@dataclass(frozen=True)
class WorkRequest:
    input_text: str
    iterations: int


@dataclass(frozen=True)
class WorkResult:
    input_text: str
    iterations: int
    checksum: int
    digest: str
    duration_ms: float
