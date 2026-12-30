# 🗝️ Contraseñas y gestores

## 🎯 Objetivos

- Calcular la entropía de una contraseña aleatoria e interpretar el resultado.
- Aplicar las reglas vigentes de NIST y descartar mitos.
- Explicar qué protege un gestor de contraseñas y qué riesgo concentra.

## 1. Cuánto cuesta adivinar

La **entropía** mide, en bits, cuántas posibilidades hay que probar. Para una clave elegida al azar:

```text
bits = longitud × log2(tamaño del alfabeto)
```

Cada bit adicional **duplica** el trabajo del atacante.

| Clave aleatoria | Alfabeto | Bits |
| --- | ---: | ---: |
| 8 caracteres de todo tipo | 94 | 52,4 |
| 15 letras minúsculas | 26 | 70,5 |
| 5 palabras de una lista de 7.776 | 7.776 | 64,6 |
| 6 palabras de esa lista | 7.776 | 77,5 |

A 10.000 millones de intentos por segundo, recorrer todas las claves de la primera fila toma cerca de una semana. La segunda, miles de años. **La longitud gana.**

### La trampa: la fórmula solo vale para el azar

`Colombia2026*` tiene 13 caracteres y cuatro tipos distintos. La fórmula diría 85 bits, pero nadie la eligió al azar: es una palabra, un año y un signo al final. Los programas de cracking prueban ese patrón muy pronto. **Las personas no somos generadores aleatorios.**

![Comparación de claves según bits de entropía](../0-assets/02-entropia.svg)

## 2. Lo que dice la norma hoy

NIST SP 800-63B-4 cambió costumbres muy extendidas:

| Tema | Regla |
| --- | --- |
| Longitud mínima | 15 caracteres si la contraseña es el único factor; 8 si hay MFA |
| Longitud máxima | Debería aceptar al menos 64 |
| Composición | **Prohibido** exigir mayúsculas, números y símbolos |
| Caducidad | **Prohibido** exigir cambios periódicos; se cambia si hay evidencia de compromiso |
| Lista de bloqueo | **Obligatorio** comparar con claves comunes, esperadas o filtradas |
| Gestores | **Obligatorio** permitirlos, junto con el autocompletado |
| Pistas | **Prohibido** guardar pistas visibles sin autenticación |

¿Por qué retirar reglas que parecían seguras? Porque producen conductas previsibles. Si exiges símbolo y mayúscula, aparece `Password1!`. Si exiges cambio cada 90 días, aparece `Password2!`. La regla se cumple y la seguridad no mejora.

> La norma se dirige a sistemas del gobierno de Estados Unidos. En Colombia no es obligatoria, pero es una referencia técnica sólida y pública.

## 3. Saber si una clave ya se filtró, sin revelarla

Have I Been Pwned guarda cientos de millones de claves filtradas. ¿Cómo consultarlo sin enviarle la tuya? Con **k-anonimato**:

1. Tu equipo calcula el SHA-1 de la clave: 40 caracteres hexadecimales.
2. Envía **solo los primeros 5**.
3. El servicio devuelve todos los finales que empiezan así: cientos de ellos.
4. Tu equipo busca el suyo en esa lista, localmente.

El servicio nunca sabe cuál buscabas. Usar SHA-1 aquí es aceptable porque sirve como índice, no como protección; para guardar contraseñas sería un error grave, como verás en la semana 04.

![Consulta con k-anonimato](../0-assets/03-k-anonimato.svg)

## 4. Gestores de contraseñas

El problema real no es crear una buena clave. Es crear **cien distintas** y recordarlas. Un gestor:

- genera claves aleatorias y únicas, lo que anula el credential stuffing;
- las guarda cifradas con una clave derivada de tu **contraseña maestra**;
- solo las ofrece en el dominio correcto. Si estás en `banco-seguro.example` y no en tu banco, no completa. Ese silencio es una alarma de phishing.

| Tipo | Ventaja | Riesgo |
| --- | --- | --- |
| Integrado al navegador o al sistema | Sin instalar nada | Depende de esa cuenta |
| En la nube | Sincroniza entre equipos | El proveedor es un objetivo atractivo |
| Local (archivo) | Tú controlas la copia | Si pierdes el archivo, pierdes todo |

**Concentrar es un riesgo**, y por eso la contraseña maestra debe ser larga, única y acompañada de MFA. Aun así, para casi todos el balance es favorable: el riesgo cotidiano es reutilizar claves.

### Caso: LastPass, 2022

Robaron copias de las bóvedas de usuarios. El contenido sensible estaba cifrado, pero las direcciones de los sitios no. Desde ese momento, el ataque es **sin conexión**: quien tenía una contraseña maestra corta quedó expuesto a que la adivinaran con calma.

## 5. Una frase de contraseña que sí funciona

1. Usa dados o el generador de tu gestor. No elijas tú las palabras.
2. Toma seis palabras de una lista grande.
3. No la uses en ningún otro lugar.
4. Escríbela en papel y guárdala en un sitio seguro mientras la memorizas. Un papel en casa no está al alcance de un atacante remoto.

## ✅ Comprueba que lo entendiste

1. ¿Cuántos bits suma agregar una palabra de una lista de 7.776?
2. Tu institución exige cambio cada 60 días. ¿Qué argumento darías para retirarlo y qué control pondrías en su lugar?
3. ¿Por qué el gestor ayuda contra el phishing aunque esa no sea su función principal?

[← Autenticación y factores](01-autenticacion-y-factores.md) · [Siguiente: MFA y códigos temporales →](03-mfa-y-totp.md)
