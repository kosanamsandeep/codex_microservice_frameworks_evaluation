import pytest

from shared.adapters.http import ValidationError, parse_request
from shared.config import DEFAULT_ITERATIONS, MAX_ITERATIONS


def test_parse_request_defaults():
    req = parse_request({"input": "x"})
    assert req.input_text == "x"
    assert req.iterations == DEFAULT_ITERATIONS


def test_parse_request_invalid_iterations_type():
    with pytest.raises(ValidationError):
        parse_request({"input": "x", "iterations": "nope"})


def test_parse_request_iterations_bounds():
    with pytest.raises(ValidationError):
        parse_request({"input": "x", "iterations": 0})

    with pytest.raises(ValidationError):
        parse_request({"input": "x", "iterations": MAX_ITERATIONS + 1})
