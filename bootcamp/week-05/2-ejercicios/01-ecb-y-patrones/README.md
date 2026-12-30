# 🐧 Ejercicio 01: ECB y patrones

**Tiempo**: 60 minutos · **Archivo**: `modes.py`

Cifras una imagen con una clave perfecta y aun así se reconoce. Luego lo detectas sin mirar la imagen.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-05/2-ejercicios/01-ecb-y-patrones
```

## Paso 1: Predice

El programa usa AES-256 con una clave aleatoria. ¿Se podrá reconocer la figura en `ecb.png`? Escribe por qué.

## Paso 2: Ejecuta y mira

```bash
python modes.py
```

Abre `original.png`, `ecb.png` y `ctr.png` con tu editor o visor. Están en la misma carpeta, en tu equipo.

**Responde**: la clave tiene 256 bits. ¿Qué falló entonces?

## Paso 3: Detecta ECB sin ver la imagen

En `repeated_blocks`, `blocks` ya cuenta cada bloque. Completa la suma de los que aparecen más de una vez. Pista: `blocks.values()`.

```bash
python modes.py
```

**Responde**: compara `original` y `ecb`. ¿Por qué dan el mismo número?

## Paso 4: Ejecuta dos veces

Compara la huella de los resultados en dos ejecuciones:

```bash
python modes.py > /dev/null; sha256sum ecb.png ctr.png
python modes.py > /dev/null; sha256sum ecb.png ctr.png
```

Ahora reemplaza `key = os.urandom(32)` por `key = b"k" * 32` y repite.

**Responde**: con clave fija, ¿cuál archivo no cambia? ¿Qué aprende alguien que ve dos copias de seguridad cifradas iguales?

Restaura la clave aleatoria.

## Paso 5: Traslada el caso

Una tabla guarda el salario cifrado en ECB. No tienes la clave, pero sabes cuánto gana una persona.

**Responde**: ¿qué puedes averiguar de las demás?

## ✅ Al terminar

- [ ] Reconocí la figura en `ecb.png` y no en `ctr.png`
- [ ] `repeated_blocks` distingue los dos modos
- [ ] Explico el riesgo en una tabla, no solo en una imagen

[← Teoría](../../1-teoria/04-datos-en-reposo.md) · [Siguiente: GCM y el nonce →](../02-gcm-y-nonce/README.md)
