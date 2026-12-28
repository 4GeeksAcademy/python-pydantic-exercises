from pydantic import BaseModel, ValidationError


class Ticket(BaseModel):
    id: int
    customer: str
    urgent: bool


def problems(answer):
    try:
        Ticket.model_validate_json(answer)
    except ValidationError as error:
        return [problem["loc"][0] for problem in error.errors()]
    return []


print(problems('{"id": 7, "customer": "Ana", "urgent": true}'))
print(problems('{"id": "unknown", "customer": "Ana"}'))
