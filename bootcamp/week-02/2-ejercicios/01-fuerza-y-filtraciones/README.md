# 🔍 Ejercicio 01: Fuerza y filtraciones

**Tiempo**: 60 minutos · **Archivos**: `strength.py`, `pwned.py`

Mides cuánto resiste una clave aleatoria y compruebas si una clave conocida ya se filtró, sin revelarla.

> ⚠️ Usa solo claves de prueba. No escribas las tuyas: quedarían en el historial de la terminal.

## Paso 0: Entra al entorno

Desde la raíz del repositorio ([instrucciones](../../../../labs/README.md)):

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-02/2-ejercicios/01-fuerza-y-filtraciones
```

## Paso 1: Predice y ejecuta

Antes de ejecutar, ordena de la más débil a la más fuerte: 8 caracteres de todo tipo, 15 minúsculas, 5 palabras, 6 palabras. Escribe tu orden.

```bash
python strength.py
```

**Responde**: ¿acertaste? ¿Cuál fila cambia más entre «en línea» y «sin conexión», y por qué la diferencia siempre es el mismo factor?

## Paso 2: Agrega un caso

En la lista `cases`, agrega un PIN de 4 dígitos. Ejecuta de nuevo.

**Responde**: el PIN de tu tarjeta tiene 4 dígitos y aun así protege. ¿Qué control del cajero compensa sus pocos bits?

## Paso 3: Encuentra el límite de la fórmula

Abre Python y calcula los bits que la fórmula asigna a `Colombia2026*`:

```bash
python -c "from strength import *; print(entropy_bits(13, 94))"
```

**Responde**: ¿por qué ese número es engañoso? ¿Qué suposición de la fórmula no se cumple?

## Paso 4: Completa el k-anonimato

Abre `pwned.py`. En `split_hash` falta devolver las dos partes del hash. Complétalo y prueba **sin red**:

```bash
python -c "from pwned import split_hash; print(split_hash('password'))"
```

Resultado esperado:

```text
('5BAA6', '1E4C9B93F3F0682250B6CF8331B7EE68FD8')
```

## Paso 5: Consulta

```bash
python pwned.py 'Password1!' 'Colombia2026*' 'perro azul canta lento ayer nube'
```

El número de apariciones cambia con el tiempo. Lo importante es si es cero o no.

**Responde**:

1. ¿Qué dato salió de tu equipo y qué dato no?
2. Una clave con cero apariciones, ¿es segura? Da un contraejemplo.
3. ¿Por qué un formulario de registro debería hacer esta consulta?

## ✅ Al terminar

- [ ] Agregué el PIN y expliqué qué lo compensa
- [ ] `split_hash` devuelve el resultado esperado
- [ ] Respondí las preguntas con mis palabras

[← Teoría](../../1-teoria/04-passkeys.md) · [Siguiente: Construir un TOTP →](../02-construir-totp/README.md)
