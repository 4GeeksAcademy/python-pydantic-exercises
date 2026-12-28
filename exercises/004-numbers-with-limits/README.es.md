# `004` Números con límites

Un hotel le pide a un modelo de lenguaje que lea sus reseñas. Los primeros resultados tienen los tipos correctos y, aun así, no tienen sentido: una puntuación de 9 sobre 5, una confianza de 85, un resumen vacío.

Un número puede ser un número y estar mal.

## 📝 Instrucciones:

1. Añade estos límites a `Review`:

   | Campo | Límites |
   | ----- | ------- |
   | `score` | De 1 a 5 |
   | `confidence` | De 0 a 1 |
   | `summary` | De 1 a 60 caracteres |

2. Completa `average_score(reviews)`. Recibe una lista de `Review` y retorna la media de las puntuaciones. Si la lista está vacía, retorna `None`.

## 📎 Resultado esperado:

```text
4.5
```

## 💡 Pistas:

+ `Field` añade reglas a un tipo. `ge` significa *mayor o igual* y `le`, *menor o igual*:

  ```python
  floor: int = Field(ge=0, le=20)
  name: str = Field(min_length=1, max_length=30)
  ```

+ Los límites son valores válidos: una puntuación de 5 debe aceptarse.
