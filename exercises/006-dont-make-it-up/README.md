# `006` Don't Make It Up

A company extracts data from résumés with a language model. If somebody didn't write their phone number, there are two possible answers: "there isn't one", or an invented number. The second one is much worse, because it looks correct.

Your model must have a place for "there isn't one". If a field is required and the data doesn't exist, you're asking for an invention.

## 📝 Instructions:

1. Complete `Resume` with these fields:

   | Field | Type | If it isn't there |
   | ----- | ---- | ----------------- |
   | `name` | Text | It's rejected |
   | `phone` | Text or `None` | `None` |
   | `years` | Integer or `None` | `None` |
   | `skills` | List of texts | Empty list |

2. Complete `missing(resume)`. It returns the names of the fields that are `None`, so a person can ask for them.

## 📎 Expected result:

```text
name='Eva' phone=None years=0 skills=['Excel']
['phone']
```

## 💡 Hints:

+ `str | None` means that the value can be `None`. For the field to be optional, it also needs a default value: `nickname: str | None = None`.

+ `resume.model_dump()` returns a dictionary with all the fields.

+ 0 years of experience is an answer. `None` means that we don't know. Compare with `is None`.
