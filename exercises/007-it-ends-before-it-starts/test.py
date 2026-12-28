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


def event(starts, ends):
    return {"title": "Test", "starts": starts, "ends": ends}


@pytest.mark.it("minutes should return how long the event lasts")
@pytest.mark.parametrize(
    "starts, ends, expected",
    [("2026-05-08T21:00", "2026-05-08T23:00", 120), ("2026-05-08T23:30", "2026-05-09T00:15", 45), ("2026-05-08T10:00", "2026-05-10T10:00", 2880)],
)
def test_minutes(starts, ends, expected):
    created = load("Event").model_validate(event(starts, ends))
    assert created is not None, "Your rule must return self"
    result = load("minutes")(created)
    assert result == expected, f"From {starts} to {ends}, expected {expected}, but it returned {result!r}"


@pytest.mark.it("Event should reject an end that isn't later than the start")
@pytest.mark.parametrize("ends", ["2026-05-08T09:00", "2026-05-08T21:00"])
def test_order(ends):
    model = load("Event")
    data = event("2026-05-08T21:00", ends)
    rejects(model, data, f"It starts at 21:00 and ends at {ends}")
    with pytest.raises(ValidationError, match="ends must be later than starts"):
        model.model_validate(data)


@pytest.mark.it("Event should reject dates that don't exist")
def test_wrong_date():
    rejects(load("Event"), event("2026-02-30T21:00", "2026-03-01T21:00"), "February 30 doesn't exist")
