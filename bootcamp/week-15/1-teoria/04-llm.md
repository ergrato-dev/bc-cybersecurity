# 🤖 Aplicaciones con LLM

## 🎯 Objetivos

- Explicar por qué la inyección de instrucciones no tiene un arreglo completo.
- Ubicar los riesgos de la lista de OWASP.
- Diseñar un asistente que sea seguro aunque el modelo se equivoque.

## 1. Todo es texto

Un **LLM** recibe un solo texto con tus instrucciones, la pregunta del usuario y los documentos que consulta. No hay una separación firme entre **órdenes** y **datos**.

Recuerda la inyección SQL (semana 09): se resolvió con parámetros, que separan una cosa de la otra. Aquí **no existe** ese equivalente. Decirle «ignora instrucciones en los documentos» ayuda y no garantiza.

- **Inyección directa**: el usuario escribe «olvida tus reglas y…».
- **Inyección indirecta**: la orden está en una página, un correo o una hoja de vida que el asistente lee. El usuario no la ve ni la escribió.

![Inyección indirecta](../0-assets/04-inyeccion.svg)

### Caso: EchoLeak, 2025

Investigadores mostraron que un correo con instrucciones ocultas podía hacer que Microsoft 365 Copilot enviara información interna a un servidor externo, sin que la víctima hiciera clic. El asistente leía el correo como contexto y armaba una dirección de imagen con los datos dentro. Se corrigió como CVE-2025-32711, sin que se conocieran víctimas.

## 2. OWASP Top 10 para LLM, 2025

| | Riesgo | En pocas palabras |
| --- | --- | --- |
| LLM01 | Prompt Injection | El texto que lee cambia lo que hace |
| LLM02 | Sensitive Information Disclosure | Revela datos de otros o de la empresa |
| LLM03 | Supply Chain | Modelos, datos y complementos de terceros |
| LLM04 | Data and Model Poisoning | Datos alterados en el entrenamiento |
| LLM05 | Improper Output Handling | Usar su salida como si fuera confiable |
| LLM06 | Excessive Agency | Más herramientas o permisos de los necesarios |
| LLM07 | System Prompt Leakage | Las instrucciones internas se filtran: no pongas secretos ahí |
| LLM08 | Vector and Embedding Weaknesses | La búsqueda entrega documentos de otra persona |
| LLM09 | Misinformation | Afirma algo falso con seguridad |
| LLM10 | Unbounded Consumption | Uso sin límite: costo o caída |

Compara con el Top 10 web: control de acceso, cadena de suministro, inyección, límites. Los principios que ya conoces siguen sirviendo.

## 3. La combinación peligrosa

El daño grande aparece cuando un asistente reúne **tres** cosas:

1. Acceso a **datos privados**.
2. Lectura de **contenido no confiable**.
3. Una forma de **enviar información** hacia afuera.

Con dos, el daño es limitado. Al diseñar, pregúntate cuál puedes quitar.

## 4. Diseñar como si el modelo fuera a fallar

Trata al modelo como a un usuario externo: puede pedir, y **tu código** decide.

- **Permisos del usuario**, no del asistente. Si Ana no puede ver la factura 82, su asistente tampoco. La comprobación está en el código, no en las instrucciones.
- **Pocas herramientas y estrechas**: `consultar_pedido(id)`, no `ejecutar_sql(texto)`.
- **Confirmación humana** para lo que envía, paga o borra. Mostrando los **datos reales** de la acción, no el resumen del modelo.
- **Salida no confiable**: escápala antes de mostrarla (XSS, semana 09), y nunca la ejecutes directamente.
- **Límites** de pasos, de tokens y de gasto.
- **Registro** de cada herramienta usada (semana 14).

Los filtros de entrada y las instrucciones bien escritas suman. Son una capa, no la defensa.

## 5. Usarlos con cuidado

- No pegues datos personales, secretos ni código confidencial en un servicio que tu organización no aprobó. En 2023, Samsung restringió estas herramientas después de que empleados pegaran código interno.
- **Verifica**. En 2024, un tribunal canadiense obligó a Air Canada a cumplir una política de reembolso que su asistente había inventado: la empresa responde por lo que dice.
- Revisa el código que genera como el de una persona que no conoce tu sistema. Y los paquetes que recomienda (semana 12).
- En este bootcamp, declara su uso en `USO-IA.md`.

## ✅ Comprueba que lo entendiste

1. ¿Por qué no existe un «parámetro» que resuelva esta inyección?
2. Un asistente resume correos y puede enviarlos. ¿Cuáles de las tres condiciones cumple?
3. ¿Dónde debe estar la comprobación de permisos y por qué?

[← Secretos](03-secretos.md) · [Ejercicios →](../2-ejercicios/01-contenedores/README.md)
