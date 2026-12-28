# `001` Your First Model

A language model answers with text. Your program needs data: a number that you can add, a `True` or a `False`. In the middle, somebody has to check that the answer has the shape that you expect.

That's what Pydantic does. You describe the shape once, and it checks every answer.

## 📝 Instructions:

1. In `app.py`, complete the class `Ticket` with three fields: `id` (`int`), `customer` (`str`) and `urgent` (`bool`).

2. Complete `read_ticket(data)`. It receives a dictionary and returns a `Ticket`.

3. Look at the `id` in the example: it arrives as a text. What happened to it in the result?

## 📎 Expected result:

```text
id=7 customer='Ana' urgent=True
```

## 💡 Hints:

+ A model is a class that inherits from `BaseModel`. Each field has a name and a type:

  ```python
  class Song(BaseModel):
      title: str
      seconds: int
  ```

+ `Song.model_validate({"title": "Imagine", "seconds": 183})` creates a `Song`, or raises `ValidationError`.
