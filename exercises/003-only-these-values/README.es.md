# `003` Solo estos valores

Le pides a un modelo de lenguaje la categoría de cada ticket: `DELIVERY`, `RETURN` o `BILLING`. Casi siempre obedece. A veces responde `Shipping`, porque le suena bien.

Si lo aceptas, mañana tendrás una categoría de la que nadie se ocupa.

## 📝 Instrucciones:

1. En `Triage`, haz que `category` acepte solo `DELIVERY`, `RETURN` y `BILLING`, y `priority` solo `LOW`, `MEDIUM` y `HIGH`.

2. Completa `split_answers(answers)`. Recibe una lista de textos con JSON y retorna dos valores: una lista con los objetos `Triage` válidos y el número de respuestas rechazadas.

## 📎 Resultado esperado:

```text
[Triage(category='DELIVERY', priority='HIGH')]
2
```

## 💡 Pistas:

+ `Literal` es un tipo que enumera sus valores posibles:

  ```python
  from typing import Literal

  size: Literal["S", "M", "L"]
  ```

+ `Literal` también distingue mayúsculas y minúsculas. `Delivery` no es `DELIVERY`.
