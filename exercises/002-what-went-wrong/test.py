import importlib.util
import sys
from pathlib import Path

import pytest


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


@pytest.mark.it("A correct answer should have no problems")
def test_no_problems():
    result = load("problems")('{"id": 7, "customer": "Ana", "urgent": true}')
    assert result == [], f"Expected [], but it returned {result!r}"


@pytest.mark.it("problems should return the names of the fields that failed")
@pytest.mark.parametrize(
    "answer, fields",
    [
        ('{"id": "unknown", "customer": "Ana"}', ["id", "urgent"]),
        ('{"id": 7, "customer": null, "urgent": true}', ["customer"]),
        ("{}", ["customer", "id", "urgent"]),
    ],
)
def test_problems(answer, fields):
    result = load("problems")(answer)
    assert isinstance(result, list), f"It should return a list, but it returned {result!r}"
    assert sorted(result) == fields, f"For {answer}, expected {fields}, but it returned {result}"
