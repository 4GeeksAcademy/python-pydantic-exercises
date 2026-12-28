# `005` La factura

Un modelo de lenguaje lee fotos de facturas. Una factura no es una lista plana de campos: tiene líneas, y cada línea tiene sus propios campos.

Cuando el precio de la segunda línea está mal, quieres saber que era la segunda.

## 📝 Instrucciones:

1. Crea el modelo `Line`: `product` (`str`), `units` (`int`, 1 como mínimo) y `price` (`float`, mayor que 0).

2. Completa `Invoice`: `number` (`str`) y `lines`, una lista de `Line` con al menos una.

3. Completa `total(invoice)`, que suma las unidades por el precio de cada línea.

4. Completa `problems(data)`. Recibe un diccionario y retorna dónde está cada problema, con puntos: `lines.1.price`. Las posiciones empiezan en 0.

## 📎 Resultado esperado:

```text
25.0
['lines.1.price']
```

## 💡 Pistas:

+ Un modelo puede ser el tipo de un campo: `author: Person` o `songs: list[Song]`.

+ `Field(gt=0)` significa *mayor que*, sin incluir el 0. En una lista, `min_length` cuenta sus elementos.

+ `loc` es `("lines", 1, "price")`. Convierte cada parte en texto antes de usar `join`.
