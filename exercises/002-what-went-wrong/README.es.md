# `002` ¿Qué ha fallado?

La respuesta de un modelo de lenguaje llega como un texto con JSON dentro. Cuando algo está mal, "no funciona" no ayuda. Necesitas saber **qué campo** ha fallado.

## 📝 Instrucciones:

1. Completa `problems(answer)`. Recibe un texto con JSON y retorna una lista con los nombres de los campos que tienen un problema.

2. Si todo está bien, retorna una lista vacía.

## 📎 Resultado esperado:

```text
[]
['id', 'urgent']
```

## 💡 Pistas:

+ `Ticket.model_validate_json(text)` lee el JSON y lo comprueba en un solo paso. No necesitas `json.loads`.

+ Captura el error con `except ValidationError as error`. Después, `error.errors()` es una lista de diccionarios. Imprime uno y mira la clave `loc`.

+ `loc` es una tupla, porque un campo puede estar dentro de otro. Aquí necesitas su primer valor.
