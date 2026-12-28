from pydantic import BaseModel


class Resume(BaseModel):
    name: str
    phone: str | None = None
    years: int | None = None
    skills: list[str] = []


def missing(resume):
    return [name for name, value in resume.model_dump().items() if value is None]


resume = Resume.model_validate({"name": "Eva", "years": 0, "skills": ["Excel"]})
print(resume)
print(missing(resume))
