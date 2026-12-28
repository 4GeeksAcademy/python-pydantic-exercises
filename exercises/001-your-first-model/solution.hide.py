from pydantic import BaseModel


class Ticket(BaseModel):
    id: int
    customer: str
    urgent: bool


def read_ticket(data):
    return Ticket.model_validate(data)


print(read_ticket({"id": "7", "customer": "Ana", "urgent": True}))
