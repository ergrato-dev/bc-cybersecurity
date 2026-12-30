# 🧯 Respuesta a incidentes

## 🎯 Objetivos

- Ordenar las acciones de las primeras horas.
- Contener sin destruir evidencia.
- Decidir a quién se informa, cuándo y qué.

## 1. Se prepara antes

Durante un incidente hay prisa, cansancio y presión. No es momento de buscar el teléfono del proveedor. Un plan útil cabe en pocas páginas:

- **Quién decide** apagar un servicio, y quién lo reemplaza de madrugada.
- **Contactos**: técnicos, jurídicos, comunicaciones, proveedor, autoridades.
- **Un canal alterno**: si entraron al correo, no coordines por correo.
- **Accesos de emergencia**, probados.
- **Guías cortas** para los casos probables: cuenta robada, equipo cifrado, clave publicada.

Y se **ensaya**. Un ejercicio de mesa de una hora revela más que cien páginas.

## 2. Las etapas

![Ciclo de respuesta a incidentes](../0-assets/03-ciclo.svg)

| Etapa | Pregunta |
| --- | --- |
| **Preparar** | ¿Estamos listos? |
| **Detectar y analizar** | ¿Qué pasa y qué alcance tiene? |
| **Contener** | ¿Cómo evitamos que crezca? |
| **Erradicar** | ¿Cómo sacamos al atacante y cerramos la entrada? |
| **Recuperar** | ¿Cómo volvemos a operar con confianza? |
| **Aprender** | ¿Qué cambiamos? |

No es una línea recta: al erradicar aparece otro equipo afectado y se vuelve a analizar. La guía actual de NIST, SP 800-61 revisión 3 (2025), integra estas tareas en la gestión continua del riesgo, en lugar de tratarlas como un proyecto aparte.

## 3. Contener

Primero, **detener el daño**. Segundo, **conservar la evidencia**. A veces se contradicen.

| Acción | Efecto |
| --- | --- |
| Aislar el equipo de la red | Corta al atacante y conserva la memoria |
| Apagarlo | Pierde lo que estaba en memoria |
| Revocar **sesiones y tokens** | Cambiar la clave sola no expulsa a quien ya entró |
| Bloquear una IP | Rápido; el atacante usa otra |
| Borrar el archivo malicioso | Destruye la evidencia y le avisa |

Antes de actuar, pregúntate si conoces el **alcance**. Si cierras una cuenta y tenía tres, le avisaste y se queda con dos.

**Evidencia**: copia los registros y el disco, calcula su hash (semana 04), anota quién la tuvo y cuándo. Trabaja sobre copias. Si puede haber proceso penal, consulta antes a la parte jurídica.

Lleva una **bitácora** desde el primer minuto: hora, qué se vio, qué se hizo y quién. La memoria falla, y todo lo demás sale de ahí.

## 4. Erradicar

Cambiar la clave no basta. Busca lo que dejó: cuentas nuevas, claves SSH en `authorized_keys`, tareas programadas, tokens, reglas de reenvío en el correo. Corrige la **entrada**: si no, vuelve por el mismo lugar.

## 5. Informar

- **Por dentro**: hechos, no suposiciones. Una sola persona coordina.
- **A la SIC**: los responsables y encargados deben informar los incidentes con datos personales. Su guía indica un plazo de **15 días hábiles** desde que se detectan.
- **A ColCERT**, el equipo nacional de respuesta, y a la Fiscalía si hay delito.
- **A las personas afectadas**: qué pasó, qué datos suyos, qué hace la organización y qué pueden hacer ellas. En lenguaje sencillo y sin minimizar.

«No hay evidencia de que accedieran a sus datos» es engañoso si la razón es que **no había registros**.

### Caso: Uber, 2016

Robaron datos de 57 millones de personas. La empresa pagó 100.000 dólares a los atacantes, lo presentó como una recompensa por fallos y no informó durante un año. En 2022, su antiguo director de seguridad fue condenado por **obstrucción**: la intrusión fue un incidente; ocultarla, un delito.

## ✅ Comprueba que lo entendiste

1. Encuentras un equipo comprometido. ¿Lo apagas?
2. ¿Por qué cambiar la contraseña puede no sacar al atacante?
3. ¿Quién tomaría la decisión de detener el servicio en tu dominio?

[← Detección](02-deteccion.md) · [Siguiente: Recuperar y aprender →](04-recuperar-y-aprender.md)
