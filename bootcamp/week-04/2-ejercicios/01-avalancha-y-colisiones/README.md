# 🧬 Ejercicio 01: Avalancha y colisiones

**Tiempo**: 60 minutos · **Archivo**: `hashes.py`

Observas cómo se comporta un hash y compruebas por qué su tamaño importa.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-04/2-ejercicios/01-avalancha-y-colisiones
```

## Paso 1: Un salto de línea invisible

Predice si estos dos resultados serán iguales:

```bash
echo 'hola' | sha256sum
printf 'hola' | sha256sum
```

**Responde**: ¿qué agrega `echo`? Explica por qué dos personas pueden obtener hashes distintos del «mismo» texto.

## Paso 2: Verifica un archivo

```bash
cd /tmp
printf 'version 1\n' > programa.txt
sha256sum programa.txt > programa.sha256
sha256sum -c programa.sha256
printf 'x' >> programa.txt
sha256sum -c programa.sha256
```

Ahora actúa como atacante: modifica el archivo **y** haz que la comprobación diga `OK`. Escribe el comando que usaste.

**Responde**: ¿contra qué protege este método y contra qué no?

```bash
cd /work/week-04/2-ejercicios/01-avalancha-y-colisiones
```

## Paso 3: Mide la avalancha

```bash
python hashes.py
```

**Responde**: el promedio esperado es 128. ¿Por qué la mitad y no todos? Pista: ¿qué sabrías si cambiaran siempre todos?

## Paso 4: Encuentra una colisión

En `find_collision` falta comprobar si el valor ya apareció. Complétalo y ejecuta:

```bash
python hashes.py 16 24 32
```

Completa la tabla con tus resultados:

| Bits | 2^(n/2) | Intentos obtenidos |
| ---: | ---: | ---: |
| 16 | 256 | |
| 24 | 4.096 | |
| 32 | 65.536 | |

**Responde**: tus intentos no son idénticos a 2^(n/2), pero sí cercanos. ¿Cuántos harían falta para 256 bits? ¿Cabrían en la memoria de tu equipo?

## Paso 5: Preimagen contra colisión

Hallar **otro** documento con el mismo hash de 32 bits que `documento-0` requiere cerca de 4.300 millones de intentos.

**Responde**: explica con el ejemplo de los cumpleaños por qué es mucho más difícil que lo que acabas de hacer.

## ✅ Al terminar

- [ ] Falsifiqué la comprobación y expliqué el límite
- [ ] La tabla tiene mis resultados
- [ ] Distingo colisión de segunda preimagen

[← Teoría](../../1-teoria/04-integridad-y-hmac.md) · [Siguiente: Ataque de diccionario →](../02-ataque-de-diccionario/README.md)
