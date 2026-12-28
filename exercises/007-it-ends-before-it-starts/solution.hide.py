from datetime import datetime

from pydantic import BaseModel, ValidationError, model_validator


class Event(BaseModel):
    title: str
    starts: datetime
    ends: datetime

    @model_validator(mode="after")
    def check_order(self):
        if self.ends <= self.starts:
            raise ValueError("ends must be later than starts")
        return self


def minutes(event):
    return int((event.ends - event.starts).total_seconds() / 60)


dinner = {"title": "Dinner", "starts": "2026-05-08T21:00", "ends": "2026-05-08T23:00"}
print(minutes(Event.model_validate(dinner)))

try:
    Event.model_validate({**dinner, "ends": "2026-05-08T09:00"})
except ValidationError as error:
    print(error.errors()[0]["msg"])
