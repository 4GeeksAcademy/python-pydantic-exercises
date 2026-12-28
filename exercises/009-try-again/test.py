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


GOOD = '{"category": "BILLING", "priority": "HIGH"}'
BAD = '{"category": "Payments", "priority": "HIGH"}'


class FakeModel:
    """Give the prepared answers one by one, and remember what it received."""

    def __init__(self, *answers):
        self.answers = answers
        self.calls = []

    def __call__(self, messages):
        assert len(self.calls) < 20, "It never stops asking. Use max_attempts"
        self.calls.append([dict(message) for message in messages])
        return self.answers[min(len(self.calls), len(self.answers)) - 1]


@pytest.mark.it("If the first answer is right, it should call the model only once")
def test_first_answer():
    model = FakeModel(GOOD)
    result = load("get_triage")("You charged me twice", model)
    assert getattr(result, "category", None) == "BILLING", f"It returned {result!r}"
    assert model.calls == [[{"role": "user", "content": "You charged me twice"}]], f"The model received {model.calls}"


@pytest.mark.it("If an answer is wrong, it should send the answer and its error to the model")
def test_sends_the_error():
    model = FakeModel(BAD, GOOD)
    result = load("get_triage")("You charged me twice", model)
    assert getattr(result, "category", None) == "BILLING", f"It returned {result!r}"
    assert len(model.calls) == 2, f"Expected 2 calls, but there were {len(model.calls)}"
    second = model.calls[1]
    assert [message["role"] for message in second] == ["user", "assistant", "user"], f"The second call received {second}"
    assert second[1]["content"] == BAD, "The assistant message should be the answer that you received"
    assert "category" in second[2]["content"] and "BILLING" in second[2]["content"], "The last message should have the text of the error: str(error)"


@pytest.mark.it("Broken JSON should also get another attempt")
def test_broken_json():
    result = load("get_triage")("Hello", FakeModel("Sorry, I can't", GOOD))
    assert getattr(result, "category", None) == "BILLING", f"It returned {result!r}"


@pytest.mark.it("It should stop after max_attempts calls and return None")
@pytest.mark.parametrize("limit", [1, 3, 5])
def test_limit(limit):
    model = FakeModel(BAD)
    result = load("get_triage")("Hello", model, max_attempts=limit)
    assert result is None, f"Expected None, but it returned {result!r}"
    assert len(model.calls) == limit, f"With max_attempts={limit}, it called the model {len(model.calls)} times"


@pytest.mark.it("Other errors should not be hidden")
def test_other_errors():
    def without_network(messages):
        raise ConnectionError("no network")

    get_triage = load("get_triage")
    try:
        result = get_triage("Hello", without_network)
    except ConnectionError:
        return
    pytest.fail(f"The network failed, but it returned {result!r}. Catch only ValidationError")
