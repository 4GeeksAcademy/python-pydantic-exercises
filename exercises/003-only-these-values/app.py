from typing import Literal

from pydantic import BaseModel, ValidationError


class Triage(BaseModel):
    category: str
    priority: str


def split_answers(answers):
    # Write your code here
    return [], 0


answers = [
    '{"category": "DELIVERY", "priority": "HIGH"}',
    '{"category": "Shipping", "priority": "HIGH"}',
    '{"category": "BILLING", "priority": "very high"}',
]
valid, rejected = split_answers(answers)
print(valid)
print(rejected)
