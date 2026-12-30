# 📋 Rúbrica de evaluación - Semana 07

**Redes seguras** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Wi-Fi | Explica el ataque sin conexión y qué cambia en WPA3 | Recomienda WPA3 sin explicar | Confía en ocultar el nombre de la red |
| Firewall y zonas | Justifica cada acceso y la regla de conexiones establecidas | Escribe reglas sin política previa | Permite por defecto |
| SSH, VPN y DNS | Dice qué protege cada uno y qué no | Acierta en dos | Cree que la VPN protege de todo |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 WPA2 sin conexión | 12 | Recupera la clave débil; tiempos calculados con sus mediciones |
| 02 SSH | 14 | Entra con clave; explica la advertencia de identidad |
| 03 Firewall | 14 | Halló los dos errores; pruebas desde ambas redes |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: política | 8 | Cada acceso tiene un motivo del dominio |
| Incremento 1: firewall | 10 | `probar.py` cumple desde ambas redes; deniega por defecto |
| Incremento 2: auditor | 8 | Pasan todas las pruebas; `sshd_config` sin hallazgos |
| Incremento 2: comprobación propia | 4 | Con prueba y fuente oficial |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
