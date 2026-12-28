# `004` Numbers with Limits

A hotel asks a language model to read its reviews. The first results have the right types, and they still make no sense: a score of 9 out of 5, a confidence of 85, an empty summary.

A number can be a number and still be wrong.

## 📝 Instructions:

1. Add these limits to `Review`:

   | Field | Limits |
   | ----- | ------ |
   | `score` | From 1 to 5 |
   | `confidence` | From 0 to 1 |
   | `summary` | From 1 to 60 characters |

2. Complete `average_score(reviews)`. It receives a list of `Review` and returns the average of the scores. If the list is empty, it returns `None`.

## 📎 Expected result:

```text
4.5
```

## 💡 Hints:

+ `Field` adds rules to a type. `ge` means *greater or equal*, and `le` means *less or equal*:

  ```python
  floor: int = Field(ge=0, le=20)
  name: str = Field(min_length=1, max_length=30)
  ```

+ The limits are valid values: a score of 5 must be accepted.
