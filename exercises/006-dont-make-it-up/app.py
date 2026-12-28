from pydantic import BaseModel


class Resume(BaseModel):
    name: str
    # Write the other fields here


def missing(resume):
    # Write your code here
    pass


resume = Resume.model_validate({"name": "Eva", "years": 0, "skills": ["Excel"]})
print(resume)
print(missing(resume))
