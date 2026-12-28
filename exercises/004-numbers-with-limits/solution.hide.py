from pydantic import BaseModel, Field


class Review(BaseModel):
    score: int = Field(ge=1, le=5)
    confidence: float = Field(ge=0, le=1)
    summary: str = Field(min_length=1, max_length=60)


def average_score(reviews):
    if not reviews:
        return None
    return sum(review.score for review in reviews) / len(reviews)


reviews = [
    Review(score=5, confidence=0.9, summary="Great breakfast"),
    Review(score=4, confidence=0.7, summary="Quiet room"),
]
print(average_score(reviews))
