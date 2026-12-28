from typing import Literal

from pydantic import BaseModel, ValidationError


class Triage(BaseModel):
    category: Literal["DELIVERY", "RETURN", "BILLING"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]


def split_answers(answers):
    valid = []
    rejected = 0
    for answer in answers:
        try:
            valid.append(Triage.model_validate_json(answer))
        except ValidationError:
            rejected += 1
    return valid, rejected


answers = [
    '{"category": "DELIVERY", "priority": "HIGH"}',
    '{"category": "Shipping", "priority": "HIGH"}',
    '{"category": "BILLING", "priority": "very high"}',
]
valid, rejected = split_answers(answers)
print(valid)
print(rejected)
