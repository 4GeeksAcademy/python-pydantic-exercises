from pydantic import BaseModel, Field, ValidationError

# Create the model Line here


class Invoice(BaseModel):
    number: str
    # Write the field lines here


def total(invoice):
    # Write your code here
    pass


def problems(data):
    # Write your code here
    pass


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
