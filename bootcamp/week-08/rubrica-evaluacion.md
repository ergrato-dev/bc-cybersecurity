# 📋 Rúbrica de evaluación - Semana 08

**HTTPS/TLS y transición poscuántica** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| TLS | Ubica cifrado, firma y certificado en el saludo; dice qué se ve desde fuera | Describe el saludo sin decir para qué sirve cada paso | Cree que TLS oculta el sitio visitado |
| Verificación | Explica por qué cifrar sin verificar no protege | Sabe que `verify=False` es malo sin decir por qué | La propone como solución |
| Poscuántica | Explica «capturar hoy» y por qué el acuerdo de claves va primero | Nombra los estándares | Cree que AES-256 queda roto |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Espiar HTTP y HTTPS | 14 | Registros comparados; explica SNI y tamaños |
| 02 Verificar de verdad | 12 | Solo el servidor legítimo recibe la clave; revisó un proyecto propio |
| 03 Poscuántica | 14 | Tabla de tamaños y priorización con un dato de su dominio |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: inspección | 10 | Verificación completa; no envía nada a sitios no confiables |
| Incremento 1: evaluación | 8 | Pasa el resto de `TestAuditor` |
| Incremento 2: clasificación | 7 | Pasa `TestMigracion`; distingue firma y confidencialidad |
| Incremento 2: inventario y decisiones | 5 | Seis elementos del dominio; prueba propia |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
