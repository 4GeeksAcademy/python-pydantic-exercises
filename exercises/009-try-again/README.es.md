# `009` Inténtalo otra vez, pero no para siempre

Cuando una respuesta está mal, puedes preguntar otra vez. Y si le dices al modelo **qué** estaba mal, normalmente lo corrige.

Pero cada intento cuesta tiempo y dinero, y hay respuestas que nunca estarán bien. Necesitas un tope y saber qué hacer cuando lo alcances.

Aquí, el modelo de lenguaje es una función que recibe una lista de mensajes y retorna un texto. En este ejercicio es falsa, con las respuestas ya preparadas, así que no necesitas clave ni Internet.

## 📝 Instrucciones:

1. Completa `get_triage(ticket, ask_model, max_attempts=3)`. Empieza con una lista de un solo mensaje: `{"role": "user", "content": ticket}`.

2. Llama a `ask_model(messages)` y comprueba la respuesta con `Triage`. Si es válida, retorna el `Triage`.

3. Si no es válida, añade dos mensajes a la lista antes de intentarlo otra vez:

   - La respuesta que recibiste, con el rol `assistant`.
   - El error, con el rol `user`. El modelo necesita el texto del error para corregirlo.

4. Si sigue mal después de `max_attempts` llamadas, retorna `None`. Alguien revisará ese ticket a mano.

## 📎 Resultado esperado:

```text
category='BILLING' priority='HIGH'
```

## 💡 Pistas:

+ `for attempt in range(max_attempts)` te da el tope. Con `while True`, una respuesta terca podría costarte mucho dinero.

+ `str(error)` es un texto que dice qué campo falló y qué valores acepta.

+ Captura solo `ValidationError`. Si falla la red, es otro problema, y pedirle al modelo que corrija su respuesta no lo resuelve.
