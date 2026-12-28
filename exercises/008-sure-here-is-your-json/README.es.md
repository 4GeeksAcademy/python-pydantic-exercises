# `008` ¡Claro! Aquí tienes tu JSON

Pediste JSON y nada más. Esto es lo que llegó:

````text
Sure! Here is the ticket:

```json
{"category": "RETURN", "priority": "LOW"}
```

Do you need anything else?
````

Los datos son correctos, pero vienen envueltos. Puedes quitar el envoltorio. Lo que no puedes hacer es adivinar los datos que falten.

## 📝 Instrucciones:

1. Completa `find_json(text)`. Retorna la parte del texto que va desde el primer `{` hasta el último `}`. Si no la hay, lanza un `ValueError` con el mensaje `there is no JSON in the answer`.

2. Completa `read_triage(text)`. Usa `find_json` y retorna un `Triage`.

3. Si el JSON está cortado o una categoría está mal, no lo arregles: deja salir el `ValidationError`.

## 📎 Resultado esperado:

```text
category='RETURN' priority='LOW'
```

## 💡 Pistas:

+ `text.find("{")` retorna la primera posición y `text.rfind("}")`, la última. Retornan `-1` si no encuentran nada.

+ Recuerda que el final de un slice no se incluye.
