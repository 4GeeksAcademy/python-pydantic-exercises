import importlib.util
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", Path(__file__).parent / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


def rejects(model, data, reason):
    """Check that the model doesn't accept these values."""
    try:
        result = model.model_validate(data)
    except ValidationError:
        return
    pytest.fail(f"{reason}, but the model accepted it: {result!r}")


GOOD = {"score": 3, "confidence": 0.5, "summary": "Nice"}


@pytest.mark.it("Review should accept the values of the limits")
@pytest.mark.parametrize(
    "change",
    [{"score": 1}, {"score": 5}, {"confidence": 0}, {"confidence": 1}, {"summary": "A"}, {"summary": "A" * 60}],
)
def test_limits(change):
    try:
        load("Review").model_validate({**GOOD, **change})
    except ValidationError:
        pytest.fail(f"{change} is inside the limits, but the model rejected it")


@pytest.mark.it("Review should reject the values outside the limits")
@pytest.mark.parametrize(
    "change",
    [{"score": 0}, {"score": 6}, {"confidence": -0.1}, {"confidence": 1.1}, {"summary": ""}, {"summary": "A" * 61}],
)
def test_outside(change):
    rejects(load("Review"), {**GOOD, **change}, f"{change} is outside the limits")


@pytest.mark.it("average_score should return the average, or None without reviews")
def test_average():
    model = load("Review")
    average_score = load("average_score")
    reviews = [model.model_validate({**GOOD, "score": score}) for score in (2, 3, 5, 4)]
    assert average_score(reviews) == 3.5, f"Expected 3.5, but it returned {average_score(reviews)!r}"
    assert average_score([]) is None, "Without reviews, it should return None"
