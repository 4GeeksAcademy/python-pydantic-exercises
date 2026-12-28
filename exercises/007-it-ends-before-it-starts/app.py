from datetime import datetime

from pydantic import BaseModel, ValidationError, model_validator


class Event(BaseModel):
    title: str
    # Write the other fields and your rule here


def minutes(event):
    # Write your code here
    pass


dinner = {"title": "Dinner", "starts": "2026-05-08T21:00", "ends": "2026-05-08T23:00"}
print(minutes(Event.model_validate(dinner)))

try:
    Event.model_validate({**dinner, "ends": "2026-05-08T09:00"})
except ValidationError as error:
    print(error.errors()[0]["msg"])
