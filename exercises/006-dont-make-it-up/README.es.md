# `006` No te lo inventes

Una empresa extrae datos de currículums con un modelo de lenguaje. Si alguien no escribió su teléfono, hay dos respuestas posibles: "no aparece" o un número inventado. La segunda es mucho peor, porque parece correcta.

Tu modelo debe tener un sitio para "no aparece". Si un campo es obligatorio y el dato no existe, estás pidiendo que se lo invente.

## 📝 Instrucciones:

1. Completa `Resume` con estos campos:

   | Campo | Tipo | Si no aparece |
   | ----- | ---- | ------------- |
   | `name` | Texto | Se rechaza |
   | `phone` | Texto o `None` | `None` |
   | `years` | Entero o `None` | `None` |
   | `skills` | Lista de textos | Lista vacía |

2. Completa `missing(resume)`. Retorna los nombres de los campos que son `None`, para que una persona pueda pedirlos.

## 📎 Resultado esperado:

```text
name='Eva' phone=None years=0 skills=['Excel']
['phone']
```

## 💡 Pistas:

+ `str | None` significa que el valor puede ser `None`. Para que el campo sea opcional, necesita además un valor por defecto: `nickname: str | None = None`.

+ `resume.model_dump()` retorna un diccionario con todos los campos.

+ 0 años de experiencia es una respuesta. `None` significa que no lo sabemos. Compara con `is None`.
