# 🚦 Ejercicio 01: Control de acceso

**Tiempo**: 75 minutos · **Archivos**: `citas.py`, `probar.sh`

Una API de citas médicas autentica bien y autoriza mal. La recorres como paciente y la corriges.

> ⚖️ Cambiar el número de una dirección en un sistema ajeno para ver datos de otra persona es acceso abusivo, aunque el sistema lo permita. Practica solo aquí.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-10/2-ejercicios/01-control-de-acceso
python citas.py > /tmp/citas.log 2>&1 &
```

## Paso 1: Como Ana

```bash
curl -s -H 'Authorization: Bearer token-ana' http://localhost:5000/citas/81
```

Predice qué responde con el número 82 y compruébalo.

**Responde**: la API sabe quién es Ana. ¿Qué pregunta no se hizo?

## Paso 2: Todas

```bash
for id in $(seq 78 90); do
  curl -s -H 'Authorization: Bearer token-ana' http://localhost:5000/citas/$id | grep motivo
done
```

**Responde**: ¿cuánto tardaría en recorrer un millón? ¿Qué dos controles, además de la autorización, lo dificultarían?

## Paso 3: Vertical

Ana no ve el botón de eliminar. Eso no la detiene:

```bash
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE -H 'Authorization: Bearer token-ana' \
  http://localhost:5000/admin/citas/83
```

**Responde**: ¿cómo encontraría Ana esa ruta?

## Paso 4: Un solo lugar

Escribe una función y úsala en `show`:

```python
def visible_or_404(appointment_id: int) -> dict:
    appointment = APPOINTMENTS.get(appointment_id)
    if appointment is None or not (ROLES[g.user] == "admin" or appointment["paciente"] == g.user):
        abort(404)
    return appointment
```

En `delete`, responde 403 si el rol no es `admin`.

**Responde**: ¿por qué 404 en `show` y 403 en `delete`?

## Paso 5: El código imposible de adivinar

Los resultados usan un código aleatorio. Pide la lista como Ana:

```bash
curl -s -H 'Authorization: Bearer token-ana' http://localhost:5000/citas
curl -s -H 'Authorization: Bearer token-ana' http://localhost:5000/resultados/9ab34d
```

Corrige **ambas** rutas: la lista solo muestra lo propio (o todo, a la jefa) y el resultado se entrega solo si pertenece a una cita visible.

**Responde**: ¿por qué hay que corregir `/resultados` aunque la lista ya no muestre códigos ajenos? Nombra otros dos lugares por donde se escapa un enlace.

## Paso 6: La matriz completa

```bash
kill $!; sleep 1; python citas.py > /tmp/citas.log 2>&1 &
sleep 1; bash probar.sh
```

Todas las líneas deben decir `bien`.

**Responde**: agrega el rol «recepción», que ve las citas y no los resultados. ¿Qué filas agregarías a `probar.sh`? Escríbelas.

## ✅ Al terminar

- [ ] La matriz pasa completa
- [ ] La regla está en una función, no repetida
- [ ] Explico por qué un identificador secreto no es autorización

[← Teoría](../../1-teoria/04-configuracion-ssrf-y-errores.md) · [Siguiente: Campos y límites →](../02-campos-y-limites/README.md)
