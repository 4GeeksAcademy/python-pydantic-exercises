from pydantic import BaseModel


class Ticket(BaseModel):
    # Write the three fields here
    pass


def read_ticket(data):
    # Write your code here
    pass


print(read_ticket({"id": "7", "customer": "Ana", "urgent": True}))
