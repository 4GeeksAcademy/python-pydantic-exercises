# `009` Try Again, but Not Forever

When an answer is wrong, you can ask again. And if you tell the model **what** was wrong, it usually corrects it.

But each attempt costs time and money, and some answers will never be right. You need a limit, and you need to know what to do when you reach it.

Here, the language model is a function that receives a list of messages and returns a text. In this exercise it's a fake one, with its answers already prepared, so you don't need a key or the Internet.

## 📝 Instructions:

1. Complete `get_triage(ticket, ask_model, max_attempts=3)`. Start with a list of one message: `{"role": "user", "content": ticket}`.

2. Call `ask_model(messages)` and check the answer with `Triage`. If it's valid, return the `Triage`.

3. If it isn't valid, add two messages to the list before you try again:

   - The answer that you received, with the role `assistant`.
   - The error, with the role `user`. The model needs the text of the error to correct it.

4. If it's still wrong after `max_attempts` calls, return `None`. Somebody will review that ticket by hand.

## 📎 Expected result:

```text
category='BILLING' priority='HIGH'
```

## 💡 Hints:

+ `for attempt in range(max_attempts)` gives you the limit. With `while True`, one stubborn answer could cost you a lot of money.

+ `str(error)` is a text that says which field failed and which values it accepts.

+ Catch only `ValidationError`. If the network fails, that's another problem, and asking the model to correct its answer won't solve it.
