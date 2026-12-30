# 🎯 Priorizar

## 🎯 Objetivos

- Combinar gravedad, explotación y contexto.
- Convertir una lista de cientos en un plan con plazos.
- Documentar una excepción de forma responsable.

## 1. No se puede arreglar todo

Cada año se publican decenas de miles de CVE. Un análisis de una aplicación mediana devuelve cientos de resultados. Si todo es urgente, nada lo es.

Solo una parte pequeña de las fallas llega a explotarse, y ordenar por CVSS no la encuentra: una porción enorme de las publicadas es alta o crítica.

![Tres preguntas para priorizar](../0-assets/02-priorizar.svg)

## 2. Tres fuentes

| Fuente | Responde | Límite |
| --- | --- | --- |
| **CVSS** | ¿Qué tan grave **sería**? | No sabe si ocurre |
| **KEV** | ¿**Ya** se explotó? | Lista de CISA; incompleta, sobre todo en software poco usado |
| **EPSS** | ¿Qué probabilidad hay de que se explote en los próximos 30 días? | Es un modelo estadístico y cambia a diario |

EPSS va de 0 a 1. Un valor de 0,005 es un 0,5 %. No dice que la falla sea inofensiva; dice que hoy pocos la buscan.

A esto se suma tu **contexto**, que ninguna base tiene:

- ¿El componente es accesible desde internet?
- ¿Tu programa llega a llamar a la función vulnerable?
- ¿Qué información hay detrás?
- ¿Hay otra defensa en medio?

## 3. Una regla escrita

Con criterios acordados antes, la discusión se hace una sola vez:

| Condición | Plazo |
| --- | --- |
| Está en KEV | 2 días |
| Alta o crítica, **y** expuesta a internet o con EPSS ≥ 0,10 | 7 días |
| Alta o crítica, **o** expuesta a internet | 30 días |
| Las demás | 90 días |

Los números dependen de cada organización. Lo importante es que estén escritos, que sean cumplibles y que se midan.

Existe un método parecido, **SSVC**, que llega a una decisión —seguir, atender, actuar— mediante un árbol de preguntas en lugar de una puntuación.

## 4. Cuatro respuestas

La misma lista de la semana 01, aplicada a una falla:

1. **Corregir**: actualizar. La preferida.
2. **Mitigar**: desactivar la función, cerrar el puerto, filtrar. Compra tiempo; no reemplaza el arreglo.
3. **Evitar**: quitar el componente. A menudo nadie lo usaba.
4. **Aceptar**: con motivo, responsable y **fecha de vencimiento**.

Una excepción sin fecha es un olvido con papeles. Al vencer, la falla vuelve a la lista.

Decir «no nos afecta» también requiere explicación: *la función vulnerable solo se usa al leer archivos XML y no los leemos*. Existe un formato para comunicarlo, **VEX**.

## 5. Comprobar

Una falla se cierra cuando se **verifica** la versión en producción, no cuando se cierra la tarea. Vuelve a analizar. Recuerda a Equifax: el correo salió y el portal siguió igual.

Mide dos cosas: cuánto se tarda en corregir y cuántas están fuera de plazo. La cantidad total de hallazgos dice poco: sube solo con cambiar de herramienta.

## ✅ Comprueba que lo entendiste

1. Una falla de 9.8 en un equipo sin red y una de 7.5 en KEV en tu sitio web. ¿Cuál primero?
2. ¿Qué tres datos debe llevar una excepción?
3. ¿Por qué «reducir el número de vulnerabilidades» es una mala meta?

[← CVE y CVSS](01-cve-y-cvss.md) · [Siguiente: Cadena de suministro →](03-cadena-de-suministro.md)
