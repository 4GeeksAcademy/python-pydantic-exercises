from pydantic import BaseModel, ValidationError


class Ticket(BaseModel):
    id: int
    customer: str
    urgent: bool


def problems(answer):
    # Write your code here
    pass


print(problems('{"id": 7, "customer": "Ana", "urgent": true}'))
print(problems('{"id": "unknown", "customer": "Ana"}'))
