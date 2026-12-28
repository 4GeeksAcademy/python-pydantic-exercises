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


def line(**changes):
    return {"product": "Pen", "units": 3, "price": 2, **changes}


@pytest.mark.it("Invoice should turn each line into a Line")
def test_lines():
    invoice = load("Invoice").model_validate({"number": "B-1", "lines": [line(), line(product="Glue")]})
    assert [type(item).__name__ for item in getattr(invoice, "lines", [])] == ["Line", "Line"], f"It created {invoice!r}"


@pytest.mark.it("Invoice should reject lines that make no sense, and invoices without lines")
@pytest.mark.parametrize("lines", [[], [line(units=0)], [line(price=0)], [line(price=-2)], [{"product": "Pen"}]])
def test_wrong_lines(lines):
    rejects(load("Invoice"), {"number": "B-2", "lines": lines}, f"The lines {lines} are wrong")


@pytest.mark.it("total should add the units multiplied by the price of each line")
def test_total():
    invoice = load("Invoice").model_validate({"number": "B-3", "lines": [line(), line(units=1, price=4.5)]})
    result = load("total")(invoice)
    assert result == 10.5, f"Expected 10.5, but it returned {result!r}"


@pytest.mark.it("problems should say where each problem is")
def test_problems():
    problems = load("problems")
    assert problems({"number": "B-4", "lines": [line()]}) == [], "A correct invoice has no problems"
    result = problems({"lines": [line(units=0), line(), line(price="free")]})
    assert sorted(result or []) == ["lines.0.units", "lines.2.price", "number"], f"It returned {result!r}"
