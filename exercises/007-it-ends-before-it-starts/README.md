# `007` It Ends Before It Starts

An app creates events in your calendar from a message: "dinner on Friday from 9 to 11". Today, it created one that starts at 21:00 and ends at 09:00 of the same day.

Each field is correct on its own. What's wrong is the two of them **together**, and for that you need your own rule.

## 📝 Instructions:

1. Complete `Event`: `title` (`str`), `starts` and `ends` (`datetime`).

2. Add a rule: `ends` must be later than `starts`. If it isn't, it raises a `ValueError` with the message `ends must be later than starts`.

3. Complete `minutes(event)`. It returns how many minutes the event lasts, as an integer.

## 📎 Expected result:

```text
120
Value error, ends must be later than starts
```

## 💡 Hints:

+ Pydantic converts a text like `2026-05-08T21:00` into a `datetime`.

+ This is a rule about the complete model. It runs when all the fields are correct, and it must return `self`:

  ```python
  @model_validator(mode="after")
  def check_sizes(self):
      if self.minimum > self.maximum:
          raise ValueError("minimum is bigger than maximum")
      return self
  ```

+ If you subtract two dates, you get a value with a method called `total_seconds()`.
