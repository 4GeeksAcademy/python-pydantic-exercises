import importlib.util
import sys
from pathlib import Path

import pytest
from pydantic import BaseModel, ValidationError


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


@pytest.mark.it("read_ticket should return a Ticket with the three fields")
def test_ticket():
    result = load("read_ticket")({"id": 7, "customer": "Ana", "urgent": True})
    assert isinstance(result, BaseModel), f"Expected a Ticket, but it returned {result!r}"
    assert result.model_dump() == {"id": 7, "customer": "Ana", "urgent": True}


@pytest.mark.it("The id should be a number, even if it arrives as a text")
def test_id_is_a_number():
    result = load("read_ticket")({"id": "12", "customer": "Luis", "urgent": False})
    assert getattr(result, "id", None) == 12, f"Expected the number 12, but it returned {result!r}"


@pytest.mark.it("Tickets with missing or wrong data should be rejected")
@pytest.mark.parametrize(
    "data",
    [
        {"id": 7, "customer": "Ana"},
        {"id": "seven", "customer": "Ana", "urgent": True},
        {"id": 7, "customer": None, "urgent": True},
        {"id": 7, "customer": "Ana", "urgent": "maybe"},
    ],
)
def test_wrong_data(data):
    rejects(load("Ticket"), data, f"{data} is wrong")
