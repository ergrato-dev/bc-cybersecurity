# 🏷️ Ejercicio 01: Puntuar

**Tiempo**: 70 minutos · **Archivo**: `cvss.py`

Programas la calculadora CVSS 3.1 y descubres por qué dos expertos puntúan distinto la misma falla.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-12/2-ejercicios/01-puntuar
```

## Paso 1: Leer antes de calcular

Son fallas reales. Traduce cada vector a una frase y ordénalas de mayor a menor gravedad **sin calcular**:

| CVE | Producto | Vector |
| --- | --- | --- |
| CVE-2014-0160 | OpenSSL, «Heartbleed» | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` |
| CVE-2021-44228 | Log4j, «Log4Shell» | `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H` |
| CVE-2024-47081 | requests | `AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:N/A:N` |
| CVE-2024-56326 | Jinja2 | `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` |

**Responde**: ¿qué letra explica la diferencia entre Heartbleed y requests?

## Paso 2: La fórmula

Completa los dos `...` de `score`. Comprueba:

```bash
python cvss.py AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H \
  AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:N/A:N AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H
```

Debe dar 7.5, 10.0, 5.3 y 7.8.

**Responde**: ¿acertaste el orden? Heartbleed permitía leer la memoria de servidores de medio internet, incluidas claves privadas. ¿Te parece bien 7.5?

## Paso 3: Una letra

Parte de `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` y cambia **una** métrica cada vez. Predice cuál baja más la puntuación:

```bash
base=AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
python cvss.py $base ${base/AV:N/AV:L} ${base/AC:L/AC:H} ${base/PR:N/PR:H} ${base/UI:N/UI:R} ${base/A:H/A:N}
```

**Responde**: quitar **toda** la afectación a la disponibilidad cambia poco el resultado. ¿Qué dice eso de usar solo el número?

## Paso 4: Severidad

Completa `severity` con la tabla de la teoría. Cuida los límites: 7.0 es alta y 6.9 es media.

## Paso 5: Dos expertos

CVE-2023-43804, en urllib3, tiene dos valoraciones publicadas:

```bash
python cvss.py AV:N/AC:H/PR:H/UI:N/S:U/C:H/I:H/A:N AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N
```

La primera es del proyecto; la segunda, de NVD.

**Responde**: ¿en qué métricas difieren? ¿Quién crees que conoce mejor las condiciones de uso? Si tu política dice «lo alto se corrige en 7 días», ¿qué cambia según la fuente?

## Paso 6: Una tuya

Escribe el vector del IDOR de la semana 10: Ana, con sesión, lee las citas de otras personas y no puede modificarlas. Calcúlalo y justifica cada letra.

**Responde**: eran datos de salud. ¿Lo refleja la puntuación?

## ✅ Al terminar

- [ ] Los cuatro valores del paso 2 coinciden
- [ ] Explico un vector en voz alta sin mirar la tabla
- [ ] Sé por qué el mismo CVE puede tener dos números

[← Teoría](../../1-teoria/04-sbom.md) · [Siguiente: Dependencias →](../02-dependencias/README.md)
