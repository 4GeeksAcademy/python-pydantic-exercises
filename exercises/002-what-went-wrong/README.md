# `002` What Went Wrong?

The answer of a language model arrives as a text with JSON inside. When something is wrong, "it doesn't work" doesn't help. You need to know **which field** failed.

## 📝 Instructions:

1. Complete `problems(answer)`. It receives a text with JSON and returns a list with the names of the fields that have a problem.

2. If everything is right, it returns an empty list.

## 📎 Expected result:

```text
[]
['id', 'urgent']
```

## 💡 Hints:

+ `Ticket.model_validate_json(text)` reads the JSON and checks it in one step. You don't need `json.loads`.

+ Catch the error with `except ValidationError as error`. Then, `error.errors()` is a list of dictionaries. Print one, and look at the key `loc`.

+ `loc` is a tuple, because a field can be inside another one. Here, you need its first value.
