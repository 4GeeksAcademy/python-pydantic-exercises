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


@pytest.mark.it("Triage should accept all the categories and priorities of the list")
def test_accepts():
    model = load("Triage")
    for category in ("DELIVERY", "RETURN", "BILLING"):
        for priority in ("LOW", "MEDIUM", "HIGH"):
            model.model_validate({"category": category, "priority": priority})


@pytest.mark.it("Triage should reject any other value")
@pytest.mark.parametrize("category, priority", [("Shipping", "LOW"), ("delivery", "LOW"), ("RETURN", "URGENT"), ("", "HIGH")])
def test_rejects(category, priority):
    rejects(load("Triage"), {"category": category, "priority": priority}, f"{category!r} with {priority!r} isn't in the lists")


@pytest.mark.it("split_answers should separate the valid answers from the rejected ones")
def test_split():
    answers = [
        '{"category": "RETURN", "priority": "LOW"}',
        '{"category": "Refund", "priority": "LOW"}',
        '{"category": "BILLING", "priority": "MEDIUM"}',
        '{"category": "BILLING"}',
    ]
    result = load("split_answers")(answers)
    assert isinstance(result, tuple) and len(result) == 2, f"Return two values: valid, rejected. It returned {result!r}"
    valid, rejected = result
    assert [ticket.category for ticket in valid] == ["RETURN", "BILLING"], f"The valid ones were {valid}"
    assert rejected == 2, f"Expected 2 rejected answers, but it returned {rejected}"
