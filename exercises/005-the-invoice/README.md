# `005` The Invoice

A language model reads photos of invoices. An invoice isn't a flat list of fields: it has lines, and each line has its own fields.

When the price of the second line is wrong, you want to know that it was the second one.

## 📝 Instructions:

1. Create the model `Line`: `product` (`str`), `units` (`int`, at least 1) and `price` (`float`, greater than 0).

2. Complete `Invoice`: `number` (`str`) and `lines`, a list of `Line` with at least one.

3. Complete `total(invoice)`, which adds the units multiplied by the price of each line.

4. Complete `problems(data)`. It receives a dictionary and returns where each problem is, with dots: `lines.1.price`. The positions start at 0.

## 📎 Expected result:

```text
25.0
['lines.1.price']
```

## 💡 Hints:

+ A model can be the type of a field: `author: Person`, or `songs: list[Song]`.

+ `Field(gt=0)` means *greater than*, without including the 0. In a list, `min_length` counts its elements.

+ `loc` is `("lines", 1, "price")`. Convert each part to text before you use `join`.
