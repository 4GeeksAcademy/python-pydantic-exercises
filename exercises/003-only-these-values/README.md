# `003` Only These Values

You ask a language model for the category of each ticket: `DELIVERY`, `RETURN` or `BILLING`. Most of the time it obeys. Sometimes it answers `Shipping`, because it sounds good.

If you accept it, tomorrow you'll have a category that nobody takes care of.

## 📝 Instructions:

1. In `Triage`, make `category` accept only `DELIVERY`, `RETURN` and `BILLING`, and `priority` only `LOW`, `MEDIUM` and `HIGH`.

2. Complete `split_answers(answers)`. It receives a list of texts with JSON and returns two values: a list with the valid `Triage` objects, and the number of rejected answers.

## 📎 Expected result:

```text
[Triage(category='DELIVERY', priority='HIGH')]
2
```

## 💡 Hints:

+ `Literal` is a type that lists its possible values:

  ```python
  from typing import Literal

  size: Literal["S", "M", "L"]
  ```

+ `Literal` also distinguishes uppercase and lowercase letters. `Delivery` isn't `DELIVERY`.
