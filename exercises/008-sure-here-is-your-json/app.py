from typing import Literal

from pydantic import BaseModel


class Triage(BaseModel):
    category: Literal["DELIVERY", "RETURN", "BILLING"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]


def find_json(text):
    # Write your code here
    pass


def read_triage(text):
    # Write your code here
    pass


answer = """Sure! Here is the ticket:

```json
{"category": "RETURN", "priority": "LOW"}
```

Do you need anything else?"""
print(read_triage(answer))
