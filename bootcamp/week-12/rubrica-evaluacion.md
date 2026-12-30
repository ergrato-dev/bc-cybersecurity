# 📋 Rúbrica de evaluación - Semana 12

**Vulnerabilidades y cadena de suministro** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 📊 Distribución

| Evidencia | Peso | Cómo se obtiene |
| --- | ---: | --- |
| 🧠 Conocimiento | 30 | Quiz (15) y sustentación (15) en la clase siguiente |
| 💪 Desempeño | 40 | Ejercicios guiados y sus preguntas |
| 📦 Producto | 30 | Proyecto: incremento 1 (18) e incremento 2 (12) |

## 🧠 Conocimiento (30)

| Criterio | Logrado (100 %) | En proceso (60 %) | No logrado (0 %) |
| --- | --- | --- | --- |
| CVE y CVSS | Traduce un vector nuevo y dice qué no mide | Lee la mayoría de métricas | Toma el número como riesgo |
| Priorización | Combina CVSS, KEV, EPSS y contexto en un caso nuevo | Usa dos fuentes | Ordena solo por gravedad |
| Cadena de suministro | Relaciona cada ataque con una defensa y su límite | Relaciona algunos | Cree que la firma o el hash bastan |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Puntuar | 14 | Calculadora correcta; diferencia entre fuentes explicada |
| 02 Dependencias | 14 | Hash alterado rechazado; actualización y nombres sospechosos |
| 03 Priorizar | 12 | Regla aplicada; excepción con fecha y comprobación |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: inventario | 9 | Pasa `TestInventario`; SBOM válido |
| Incremento 1: versiones | 9 | Pasa `TestVersiones`; explica el error de comparar texto |
| Incremento 2: decisión | 7 | Pasa `TestDecision` y su prueba propia |
| Incremento 2: plan | 5 | Acciones verificables y excepción justificada para su dominio |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
