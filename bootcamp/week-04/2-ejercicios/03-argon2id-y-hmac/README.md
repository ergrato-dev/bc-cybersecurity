# 🔐 Ejercicio 03: Argon2id y HMAC

**Tiempo**: 75 minutos · **Archivos**: `calibrate.py`, `webhook.py`

Eliges parámetros con mediciones y proteges un aviso de pago contra alteración y repetición.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-04/2-ejercicios/03-argon2id-y-hmac
```

## Parte A: Argon2id

### Paso 1: Mide

```bash
python calibrate.py
```

**Responde**: tu servidor tiene 4 GiB libres y puede recibir 50 inicios de sesión a la vez. ¿Qué filas son viables? Multiplica memoria por inicios simultáneos. ¿Qué ataque facilitarías si eligieras la más costosa sin límite de intentos?

### Paso 2: Lee la cadena

```bash
python - <<'EOF'
from argon2 import PasswordHasher
hasher = PasswordHasher(memory_cost=19456, time_cost=2, parallelism=1)
for _ in range(2):
    print(hasher.hash("misma clave"))
EOF
```

**Responde**: señala algoritmo, parámetros, sal y hash. ¿Por qué cambian si la clave es la misma?

### Paso 3: Sube el costo sin molestar a nadie

```bash
python - <<'EOF'
from argon2 import PasswordHasher
old = PasswordHasher(memory_cost=1024, time_cost=1, parallelism=1)
new = PasswordHasher(memory_cost=19456, time_cost=2, parallelism=1)
stored = old.hash("canta lento")
print("¿La nueva configuración verifica el hash viejo?", new.verify(stored, "canta lento"))
print("¿Conviene recalcular?", new.check_needs_rehash(stored))
EOF
```

**Responde**: ¿por qué solo se puede recalcular en el momento en que la persona inicia sesión?

## Parte B: HMAC

### Paso 4: Comprueba la firma

```bash
python webhook.py
```

Los cinco casos dicen `ACEPTADO`: cualquiera podría fabricar un pago. En `accept`, reemplaza la condición `if not tag` por una que use `hmac.compare_digest(expected, tag)` y devuelva `"RECHAZADO: firma inválida"`.

Deben rechazarse los casos 2 y 3.

### Paso 5: Frena la repetición

El caso 4 tiene una firma auténtica: es una copia. Agrega las dos comprobaciones indicadas. Resultado esperado:

```text
1. Aviso auténtico:   ACEPTADO
2. Valor alterado:    RECHAZADO: firma inválida
3. Firma inventada:   RECHAZADO: firma inválida
4. Aviso repetido:    RECHAZADO: repetido
5. Aviso de hace 1 h: RECHAZADO: vencido
```

**Responde**:

1. ¿Por qué la hora entra en el cálculo de la firma? ¿Qué haría un atacante si no?
2. ¿Por qué se comprueba la firma **antes** de guardar en `seen`?
3. Gracias al límite de 300 segundos, ¿cuánto tiempo hay que recordar cada firma?

## ✅ Al terminar

- [ ] Elegí parámetros y justifiqué con memoria y tiempo
- [ ] Identifico cada parte de una cadena Argon2id
- [ ] Los cinco casos dan el resultado esperado

[← Ataque de diccionario](../02-ataque-de-diccionario/README.md) · [Proyecto →](../../3-proyecto/README.md)
