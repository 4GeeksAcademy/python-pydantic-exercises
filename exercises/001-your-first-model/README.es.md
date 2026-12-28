# `001` Tu primer modelo

Un modelo de lenguaje responde con texto. Tu programa necesita datos: un número que puedas sumar, un `True` o un `False`. En medio, alguien tiene que comprobar que la respuesta tiene la forma que esperas.

Eso es lo que hace Pydantic. Describes la forma una vez y él comprueba cada respuesta.

## 📝 Instrucciones:

1. En `app.py`, completa la clase `Ticket` con tres campos: `id` (`int`), `customer` (`str`) y `urgent` (`bool`).

2. Completa `read_ticket(data)`. Recibe un diccionario y retorna un `Ticket`.

3. Fíjate en el `id` del ejemplo: llega como texto. ¿Qué le ha pasado en el resultado?

## 📎 Resultado esperado:

```text
id=7 customer='Ana' urgent=True
```

## 💡 Pistas:

+ Un modelo es una clase que hereda de `BaseModel`. Cada campo tiene un nombre y un tipo:

  ```python
  class Song(BaseModel):
      title: str
      seconds: int
  ```

+ `Song.model_validate({"title": "Imagine", "seconds": 183})` crea un `Song` o lanza `ValidationError`.
