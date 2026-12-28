from pydantic import BaseModel, Field


class Review(BaseModel):
    score: int
    confidence: float
    summary: str


def average_score(reviews):
    # Write your code here
    pass


reviews = [
    Review(score=5, confidence=0.9, summary="Great breakfast"),
    Review(score=4, confidence=0.7, summary="Quiet room"),
]
print(average_score(reviews))
