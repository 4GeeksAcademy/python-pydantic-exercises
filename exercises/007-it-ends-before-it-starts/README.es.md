# `007` Termina antes de empezar

Una app crea eventos en tu calendario a partir de un mensaje: "cena el viernes de 9 a 11". Hoy ha creado uno que empieza a las 21:00 y termina a las 09:00 del mismo día.

Cada campo es correcto por separado. Lo que está mal son los dos **juntos**, y para eso necesitas una regla propia.

## 📝 Instrucciones:

1. Completa `Event`: `title` (`str`), `starts` y `ends` (`datetime`).

2. Añade una regla: `ends` debe ser posterior a `starts`. Si no lo es, lanza un `ValueError` con el mensaje `ends must be later than starts`.

3. Completa `minutes(event)`. Retorna cuántos minutos dura el evento, como entero.

## 📎 Resultado esperado:

```text
120
Value error, ends must be later than starts
```

## 💡 Pistas:

+ Pydantic convierte un texto como `2026-05-08T21:00` en un `datetime`.

+ Esta es una regla sobre el modelo completo. Se ejecuta cuando todos los campos son correctos y debe retornar `self`:

  ```python
  @model_validator(mode="after")
  def check_sizes(self):
      if self.minimum > self.maximum:
          raise ValueError("minimum is bigger than maximum")
      return self
  ```

+ Si restas dos fechas, obtienes un valor con un método llamado `total_seconds()`.
