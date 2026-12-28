from typing import Literal

from pydantic import BaseModel


class Triage(BaseModel):
    category: Literal["DELIVERY", "RETURN", "BILLING"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]


def find_json(text):
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end < start:
        raise ValueError("there is no JSON in the answer")
    return text[start : end + 1]


def read_triage(text):
    return Triage.model_validate_json(find_json(text))


answer = """Sure! Here is the ticket:

```json
{"category": "RETURN", "priority": "LOW"}
```

Do you need anything else?"""
print(read_triage(answer))
