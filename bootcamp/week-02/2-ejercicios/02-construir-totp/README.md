# ⏱️ Ejercicio 02: Construir un TOTP

**Tiempo**: 75 minutos · **Archivo**: `totp.py`

Construyes el cálculo que hace tu aplicación autenticadora y compruebas que ambas dan el mismo código.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-02/2-ejercicios/02-construir-totp
```

## Paso 1: Mira fallar la prueba

```bash
python totp.py
```

Termina con `AssertionError`: falta una línea. Los **vectores de prueba** de un RFC son entradas y salidas conocidas. Permiten comprobar una implementación sin confiar en ella.

## Paso 2: Completa el truncado

En `hotp`, `number` es un entero de hasta 10 dígitos. Reemplaza `code = number` para conservar solo los últimos `digits`.

Ejecuta de nuevo hasta ver:

```text
Vectores de los RFC: correctos
Código actual: ......
Vence en .. segundos
```

**Responde**: ¿por qué hace falta `zfill`? Busca en `check_rfc_vectors` el caso que fallaría sin él.

## Paso 3: Compáralo con tu teléfono

En tu aplicación autenticadora, agrega una cuenta manualmente:

- Nombre: `Practica TOTP`
- Clave: `JBSWY3DPEHPK3PXP`
- Tipo: basada en tiempo

Ejecuta `python totp.py` y compara. Activa el modo avión y compara otra vez.

**Responde**: ¿por qué sigue coincidiendo sin conexión? Al terminar, borra la cuenta de práctica.

## Paso 4: Mueve el reloj

Predice el resultado de cada línea antes de ejecutar:

```bash
python - <<'EOF'
from totp import totp, verify
secret = b"12345678901234567890"
code = totp(secret, 1000)
for later in (1000, 1025, 1049, 1050, 1100):
    print(later, verify(secret, code, later))
EOF
```

**Responde**: ¿en qué segundo deja de aceptarse? Calcúlalo a mano con `1000 // 30` y la ventana de 1.

## Paso 5: Encuentra la falla

`verify` tiene un problema de seguridad puesto a propósito. Ejecútalo:

```bash
python - <<'EOF'
from totp import totp, verify
secret = b"12345678901234567890"
code = totp(secret, 1000)
print("Víctima: ", verify(secret, code, 1000))
print("Atacante:", verify(secret, code, 1010))
EOF
```

Alguien que vio el código por encima del hombro entra diez segundos después.

**Responde**: ¿qué dato tendría que recordar el servidor para rechazar el segundo uso? No lo programes todavía: es parte del proyecto.

## ✅ Al terminar

- [ ] Los vectores de los RFC pasan
- [ ] Mi código coincidió con el del teléfono en modo avión
- [ ] Expliqué el segundo exacto en que vence
- [ ] Describí cómo impedir la reutilización

[← Fuerza y filtraciones](../01-fuerza-y-filtraciones/README.md) · [Siguiente: Passkey contra phishing →](../03-passkey-contra-phishing/README.md)
