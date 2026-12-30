# 🫆 Ejercicio 02: Reidentificar

**Tiempo**: 80 minutos · **Archivos**: `generar.py`, `reidentificar.py`

Un hospital publica datos «anónimos» para investigación. Los cruzas con la lista de inscritos de un torneo y luego los arreglas. Todas las personas son inventadas.

> ⚖️ Reidentificar personas reales en datos publicados puede violar la Ley 1581 y la Ley 1273. Practica solo con estos archivos.

```bash
docker compose -f labs/compose.yaml run --rm lab
cp -r week-13/2-ejercicios/02-reidentificar ~/reid && cd ~/reid
python generar.py
head -4 salud.csv torneo.csv
```

## Paso 1: Predecir

En `salud.csv` hay 600 personas, sin nombre ni documento. En `torneo.csv`, 60 con nombre.

**Responde**: ¿de cuántas de las 60 crees que se puede saber el diagnóstico?

## Paso 2: Cruzar

Completa `reidentified` y ejecuta `python reidentificar.py`.

**Responde**: ¿cuántas fueron? ¿Quién cometió el error: el hospital, el torneo o ambos?

## Paso 3: Medir

Completa `smallest_group`.

**Responde**: ¿qué significa el valor de k que obtuviste?

## Paso 4: Generalizar

Cambia `generalize`, un intento a la vez, y anota los resultados:

| Intento | Reidentificadas | k |
| --- | :---: | :---: |
| Fecha completa, sexo, municipio | | |
| Año (`row["nacimiento"][:4]`), sexo, municipio | | |
| Década (`[:3]`), sexo, municipio | | |
| Década y sexo | | |
| Solo década | | |

**Responde**: ¿con cuál llegas a k ≥ 5? ¿Qué pregunta de salud pública ya no se puede contestar con esos datos?

## Paso 5: El municipio pequeño

Con década, sexo y municipio, la mayoría de los grupos tiene 5 personas o más. Averigua cuáles no:

```bash
python - <<'EOF'
from collections import Counter
from reidentificar import read
groups = Counter((r["nacimiento"][:3] + "0", r["sexo"], r["municipio"]) for r in read("salud.csv"))
small = [(g, n) for g, n in groups.items() if n < 5]
print(len(small), "grupos con menos de 5, de", len(groups))
print(Counter(g[2] for g, _ in small))
EOF
```

**Responde**: en lugar de quitar el municipio a todos, ¿qué otra solución afecta a menos filas? ¿Es justo para quien vive en Nobsa que sus datos nunca aparezcan en los estudios?

## Paso 6: Cuando k no alcanza

**Responde**: en un grupo de 6 personas, las 6 tienen diabetes. ¿Qué k tiene? ¿Qué aprende alguien que sabe que su vecina está en ese grupo?

## ✅ Al terminar

- [ ] La tabla tiene los cinco intentos
- [ ] Llegué a k ≥ 5 y dije qué se perdió
- [ ] Explico por qué quitar el nombre no anonimiza

[← Rastreo](../01-rastreo/README.md) · [Siguiente: Cebolla →](../03-cebolla/README.md)
