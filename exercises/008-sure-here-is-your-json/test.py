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


GOOD = '{"category": "RETURN", "priority": "LOW"}'


@pytest.mark.it("find_json should return the JSON without its wrapping")
@pytest.mark.parametrize("text", [GOOD, f"```json\n{GOOD}\n```", f"Sure! {GOOD} Anything else?", f"\n\n{GOOD}\n"])
def test_find_json(text):
    result = load("find_json")(text)
    assert result == GOOD, f"It returned {result!r}"


@pytest.mark.it("find_json should keep the objects that are inside others")
def test_nested():
    text = 'Here: {"ticket": {"id": 1}, "ok": true}.'
    assert load("find_json")(text) == '{"ticket": {"id": 1}, "ok": true}'


@pytest.mark.it("Without JSON, it should raise a ValueError with a clear message")
@pytest.mark.parametrize("text", ["", "I can't help you with that.", '{"category": "RET', "} nothing {"])
def test_no_json(text):
    find_json = load("find_json")
    try:
        result = find_json(text)
    except ValueError as error:
        assert "there is no JSON in the answer" in str(error), f"The message was {str(error)!r}"
        return
    pytest.fail(f"There is no complete JSON in {text!r}, but it returned {result!r}")


@pytest.mark.it("read_triage should return a Triage, and never fix wrong data")
def test_read_triage():
    read_triage = load("read_triage")
    result = read_triage(f"Of course!\n```json\n{GOOD}\n```")
    assert getattr(result, "category", None) == "RETURN", f"It returned {result!r}"
    for wrong in ('Sure: {"category": "Refund", "priority": "LOW"}', '{"category": "RETURN"}'):
        try:
            result = read_triage(wrong)
        except ValidationError:
            continue
        pytest.fail(f"The answer {wrong!r} is wrong, but it returned {result!r}")
