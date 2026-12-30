# 🎯 Ejercicio 03: Priorizar

**Tiempo**: 60 minutos · **Archivos**: `hallazgos.json`, `priorizar.py`

Tienes diez hallazgos y tiempo para corregir tres esta semana. Comparas el orden por gravedad con el orden por riesgo.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-12/2-ejercicios/03-priorizar
python priorizar.py
```

## Paso 1: Solo CVSS

Con `deadline` sin completar, todos tienen 0 días. Escribe los tres que corregirías mirando **solo** la columna de CVSS.

## Paso 2: La regla

Completa `deadline` y ejecuta de nuevo.

**Responde**: ¿cuáles cambiaron? Busca Heartbleed: ¿en qué lugar estaba por CVSS y en cuál quedó?

## Paso 3: La trampa de la lista

La puerta trasera de `xz` tiene 10.0 y EPSS de 0,909, y no está en KEV.

**Responde**: ¿por qué «no está en KEV» no significa «no se explota»? El equipo no tiene red. ¿Mantendrías los 7 días?

## Paso 4: Contexto que la regla no conoce

CVE-2023-38545 solo afecta a `curl` cuando usa un proxy SOCKS5, y esa tarea no lo usa. CVE-2020-14343 requiere que un atacante controle el archivo YAML.

Escribe una excepción para **una** de las dos:

| Campo | |
| --- | --- |
| Falla y sistema | |
| Por qué no nos afecta | |
| Cómo lo comprobé | |
| Responsable | |
| Vence el | |

**Responde**: ¿qué cambio futuro volvería falsa tu justificación?

## Paso 5: Plan

Con la salida final, escribe el plan de la semana: tres acciones, con responsable y **cómo verificarás** cada una. Incluye una mitigación para algo que no alcances a actualizar.

**Responde**: tu jefe pregunta por qué dejas para después un 9.8. Contesta en tres frases, sin siglas.

## ✅ Al terminar

- [ ] `deadline` aplica las cuatro condiciones
- [ ] La excepción tiene fecha y comprobación
- [ ] El plan dice cómo se verifica

[← Dependencias](../02-dependencias/README.md) · [Proyecto →](../../3-proyecto/README.md)
