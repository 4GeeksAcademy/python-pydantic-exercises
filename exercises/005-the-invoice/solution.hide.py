from pydantic import BaseModel, Field, ValidationError


class Line(BaseModel):
    product: str
    units: int = Field(ge=1)
    price: float = Field(gt=0)


class Invoice(BaseModel):
    number: str
    lines: list[Line] = Field(min_length=1)


def total(invoice):
    return sum(line.units * line.price for line in invoice.lines)


def problems(data):
    try:
        Invoice.model_validate(data)
    except ValidationError as error:
        return [".".join(str(part) for part in problem["loc"]) for problem in error.errors()]
    return []


good = {
    "number": "A-15",
    "lines": [
        {"product": "Paper", "units": 2, "price": 5},
        {"product": "Ink", "units": 1, "price": 15},
    ],
}
bad = {
    "number": "A-16",
    "lines": [
        {"product": "Paper", "units": 2, "price": 5},
        {"product": "Ink", "units": 1, "price": "free"},
    ],
}
print(total(Invoice.model_validate(good)))
print(problems(bad))
