from typing import Literal

from pydantic import BaseModel, ValidationError


class Triage(BaseModel):
    category: Literal["DELIVERY", "RETURN", "BILLING"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]


def get_triage(ticket, ask_model, max_attempts=3):
    # Write your code here
    pass


# A fake language model: the first answer is wrong, and the second one is right
answers = [
    '{"category": "Payments", "priority": "HIGH"}',
    '{"category": "BILLING", "priority": "HIGH"}',
]


def fake_model(messages):
    return answers.pop(0)


print(get_triage("You charged me twice!", fake_model))
