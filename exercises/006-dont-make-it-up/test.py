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


@pytest.mark.it("Resume should work only with the name")
def test_only_name():
    try:
        resume = load("Resume").model_validate({"name": "Eva"})
    except ValidationError as error:
        pytest.fail(f"Only the name should be required. These fields failed: {[e['loc'][0] for e in error.errors()]}")
    assert resume.model_dump() == {"name": "Eva", "phone": None, "years": None, "skills": []}, f"It created {resume!r}"


@pytest.mark.it("Resume should accept None, and reject a résumé without a name")
def test_none_and_name():
    model = load("Resume")
    assert model.model_validate({"name": "Leo", "phone": None, "years": None}).phone is None
    rejects(model, {"phone": "555-0101"}, "There is no name")
    rejects(model, {"name": "Leo", "years": "many"}, "The years aren't a number")


@pytest.mark.it("missing should return only the fields that are None")
@pytest.mark.parametrize(
    "data, expected",
    [
        ({"name": "Eva", "years": 0}, ["phone"]),
        ({"name": "Leo"}, ["phone", "years"]),
        ({"name": "Ana", "phone": "555-0102", "years": 4}, []),
    ],
)
def test_missing(data, expected):
    result = load("missing")(load("Resume").model_validate(data))
    assert result == expected, f"For {data}, expected {expected}, but it returned {result!r}"
