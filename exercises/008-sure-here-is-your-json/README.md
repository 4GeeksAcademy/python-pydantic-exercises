# `008` Sure! Here Is Your JSON

You asked for JSON and nothing else. This is what arrived:

````text
Sure! Here is the ticket:

```json
{"category": "RETURN", "priority": "LOW"}
```

Do you need anything else?
````

The data is correct, but it comes wrapped. You can remove the wrapping. What you can't do is guess the data that is missing.

## 📝 Instructions:

1. Complete `find_json(text)`. It returns the part of the text that goes from the first `{` to the last `}`. If there isn't one, it raises a `ValueError` with the message `there is no JSON in the answer`.

2. Complete `read_triage(text)`. It uses `find_json` and returns a `Triage`.

3. If the JSON is cut or a category is wrong, don't fix it: let the `ValidationError` out.

## 📎 Expected result:

```text
category='RETURN' priority='LOW'
```

## 💡 Hints:

+ `text.find("{")` returns the first position, and `text.rfind("}")` the last one. They return `-1` if they find nothing.

+ Remember that the end of a slice isn't included.
