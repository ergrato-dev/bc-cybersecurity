# 🔌 Ejercicio 02: Campos y límites

**Tiempo**: 75 minutos · **Archivos**: `cuentas.py`, `adivinar.py`

Una API entrega y acepta campos de más, y permite adivinar un código sin freno.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-10/2-ejercicios/02-campos-y-limites
python cuentas.py > /tmp/cuentas.log 2>&1 &
```

Cada vez que cambies el código, reinicia:

```bash
kill $!; sleep 1; python cuentas.py > /tmp/cuentas.log 2>&1 &
```

## Paso 1: Lo que no se ve

```bash
curl -s http://localhost:5000/usuarios/luis
```

**Responde**: la aplicación móvil muestra solo nombre y ciudad. ¿Quién más ve el resto? ¿Qué haría un atacante con miles de estos correos?

Corrige `profile` con una lista cerrada de campos públicos.

## Paso 2: Un campo de regalo

```bash
curl -s -X PATCH -H 'Content-Type: application/json' -d '{"ciudad": "Cali"}' http://localhost:5000/usuarios/ana
curl -s -X PATCH -H 'Content-Type: application/json' -d '{"rol": "admin"}' http://localhost:5000/usuarios/ana
```

**Responde**: ¿cómo supo Ana que existía el campo `rol`? Relaciónalo con el paso 1.

## Paso 3: Lista cerrada de entrada

Define `EDITABLE = {"ciudad", "correo"}`. Si `changes` trae otra clave, responde 400. La respuesta tampoco debe incluir `clave_hash`.

Comprueba los dos casos del paso 2.

**Responde**: cambiar el correo está permitido. ¿Qué podría hacer alguien que toma por un minuto la sesión abierta de Ana? ¿Qué pedirías antes de ese cambio?

## Paso 4: Diez mil posibilidades

```bash
python adivinar.py
```

**Responde**: ¿cuánto tardó? El código vence en 10 minutos. ¿Sirve de algo ese vencimiento?

## Paso 5: Un límite

Completa `recover` con las instrucciones del comentario: máximo 5 intentos por minuto. Para responder usa `abort(429)`.

Repite `adivinar.py`. Debe frenarse en el intento 6.

**Responde**:

1. Con 5 intentos por minuto y 10 minutos de vigencia, ¿qué probabilidad tiene un atacante de acertar un código?
2. Este límite es **global**. ¿Qué le pasa a Luis si alguien ataca a Ana? ¿Por qué clave lo separarías?
3. Si lo separas solo por IP, ¿cómo lo evita un atacante con mil equipos?

## Paso 6: Un código mejor

**Responde**: compara un código de 4 dígitos, uno de 6 y un enlace con `secrets.token_urlsafe(32)`. ¿Cuál necesita límite para ser seguro y cuál no?

## ✅ Al terminar

- [ ] El perfil público tiene dos campos
- [ ] `rol` se rechaza con 400
- [ ] El ataque se frena en el intento 6
- [ ] Expliqué el defecto de un límite global

[← Control de acceso](../01-control-de-acceso/README.md) · [Siguiente: SSRF y errores →](../03-ssrf-y-errores/README.md)
