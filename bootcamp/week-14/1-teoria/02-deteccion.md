# 🚨 Detección

## 🎯 Objetivos

- Convertir un comportamiento sospechoso en una regla.
- Medir una alerta por sus aciertos y sus falsas alarmas.
- Usar señuelos y un vocabulario común.

## 1. De evento a incidente

- **Evento**: algo que ocurrió. Un inicio de sesión.
- **Alerta**: un evento o una combinación que merece mirarse.
- **Incidente**: se confirmó un daño o una violación de la política.

La mayoría de los eventos son normales, y la mayoría de las alertas no son incidentes. El trabajo consiste en reducir ese embudo sin perder lo importante.

## 2. Tres formas de detectar

| Forma | Ejemplo | Límite |
| --- | --- | --- |
| **Indicador** conocido | Una IP o un hash de una lista | El atacante lo cambia en minutos |
| **Comportamiento** | Un usuario lee 300 registros en 5 minutos | Requiere conocer lo normal |
| **Anomalía** | «Nunca se había conectado a las 3 a. m.» | Muchas falsas alarmas |

Las reglas de comportamiento duran más: cambiar de IP es fácil, cambiar de método no.

![Dos ataques, dos formas en el registro](../0-assets/02-patrones.svg)

Compara dos ataques a contraseñas:

- **Fuerza bruta**: muchas claves contra **una** cuenta. Se ve contando fallos por usuario.
- **Rociado** (*password spraying*): **una** clave común contra muchas cuentas. Cada cuenta tiene un solo fallo, y el límite por usuario no se activa. Se ve contando **usuarios distintos por origen**.

La misma información, agrupada por otro campo, muestra lo que antes no se veía.

## 3. Falsas alarmas

Una alerta que suena cincuenta veces al día por nada termina silenciada.

### Caso: Target, 2013

Robaron los datos de unos 40 millones de tarjetas de esta cadena de tiendas. Las herramientas **detectaron** el programa malicioso y avisaron. El equipo recibía tantas alertas que no actuó sobre esa. La detección había funcionado; la respuesta no.

Mide cada regla:

- **Precisión**: de las alertas que sonaron, ¿cuántas eran reales?
- **Cobertura**: de los ataques que hubo, ¿cuántos avisó?

Subir el umbral mejora la primera y empeora la segunda. Cada alerta debe llevar **qué hacer** cuando suena, quién la atiende y qué tan urgente es. Si nadie va a actuar, no es una alerta: es un dato para un informe.

## 4. Señuelos

Un **señuelo** (*honeytoken*) es algo que nadie legítimo tocaría: un usuario `admin_respaldo` que no existe, un registro de cliente falso, una clave de nube sin permisos guardada en un archivo. Si alguien lo usa, casi no hay falsas alarmas. Es barato y muy eficaz.

## 5. Un vocabulario común

**MITRE ATT&CK** es un catálogo público de técnicas observadas en ataques reales, organizadas por objetivo: acceso inicial, persistencia, robo de credenciales, exfiltración. El rociado es la técnica T1110.003.

Sirve para preguntarse «¿cuáles de estas veríamos?» y descubrir vacíos. **Sigma** es un formato abierto para escribir reglas que se traducen a distintos SIEM.

## ✅ Comprueba que lo entendiste

1. ¿Por qué un límite de intentos por usuario no detiene un rociado?
2. Una regla suena 100 veces y 2 son reales. ¿Qué precisión tiene? ¿Qué harías?
3. Inventa un señuelo para tu dominio.

[← Registros](01-registros.md) · [Siguiente: Respuesta →](03-respuesta.md)
