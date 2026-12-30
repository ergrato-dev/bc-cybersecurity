# 🔐 Cifrado simétrico

## 🎯 Objetivos

- Explicar qué protege el cifrado simétrico y qué no.
- Justificar por qué la seguridad está en la clave y no en el secreto del algoritmo.
- Reconocer AES y ChaCha20 y cuándo se usa cada uno.

## 1. Una clave para cerrar y abrir

En el **cifrado simétrico**, la misma clave cifra y descifra.

```text
texto claro  + clave → cifrar    → texto cifrado
texto cifrado + clave → descifrar → texto claro
```

Es rápido: un procesador común cifra varios gigabytes por segundo. Por eso protege discos, copias de seguridad, bases de datos y casi todo el contenido que viaja por internet.

Su problema es otro: **¿cómo le haces llegar la clave a la otra persona?** Si tienes un canal seguro para eso, quizá podías enviar el mensaje por ahí. La respuesta llega en la semana 06. Esta semana, quien cifra y quien descifra suele ser el mismo: tú, en otro momento.

## 2. El algoritmo es público

El **principio de Kerckhoffs**, de 1883, dice que un sistema debe seguir siendo seguro aunque se conozca todo de él, menos la clave.

- Un algoritmo secreto se filtra: basta un exempleado o alguien que analice el programa.
- Una clave filtrada se cambia en segundos. Un algoritmo filtrado obliga a rediseñar.
- Un algoritmo público lleva años resistiendo a quienes intentan romperlo a la vista de todos.

Desconfía de «cifrado propietario de grado militar». Es una señal de alarma, no una garantía.

## 3. De César a AES

**César** desplaza cada letra. Solo hay 25 claves: se prueban a mano.

**La sustitución** cambia cada letra por otra. Hay 26! claves, cerca de 2^88, y aun así se rompe en minutos: la letra más frecuente del español sigue siéndolo en el texto cifrado. **Un espacio de claves enorme no basta si el resultado conserva patrones.** Recuérdalo al estudiar los modos.

**La libreta de un solo uso** combina el mensaje con una clave aleatoria igual de larga mediante XOR:

```text
mensaje  0110
clave    1011   (al azar, usada una sola vez)
cifrado  1101
```

Es irrompible, pero exige una clave tan larga como todo lo que cifres y **no repetirla nunca**. Si se repite, al combinar los dos cifrados la clave desaparece y quedan los mensajes mezclados entre sí. Lo comprobarás en el ejercicio 02.

## 4. AES

**AES** es el estándar desde 2001 (FIPS 197), elegido en un concurso público internacional. Es un **cifrador de bloque**: toma 16 bytes y una clave y devuelve 16 bytes.

| Clave | Vueltas internas | Uso |
| --- | ---: | --- |
| 128 bits | 10 | Suficiente hoy |
| 256 bits | 14 | Margen adicional, también frente a computación cuántica |

Probar 2^128 claves es inviable. Los sistemas reales con AES no caen por AES. Caen por la clave («empresa2024»), por el modo mal elegido o porque la clave estaba junto a los datos.

Los procesadores actuales incluyen instrucciones para AES. Donde no existen, como en algunos dispositivos económicos, se usa **ChaCha20**, un cifrador de flujo rápido en software. Ambos son buenas opciones.

DES, 3DES y RC4 están retirados. Si los encuentras, hay que migrar.

![Cifrado simétrico y dónde falla](../0-assets/01-simetrico.svg)

## 5. Lo que el cifrado no hace

| Expectativa | Realidad |
| --- | --- |
| «Está cifrado, nadie lo altera» | El cifrado solo oculta. Detectar cambios exige **autenticación** |
| «No se sabe nada del contenido» | Se ven tamaño, hora y destinatario |
| «Está protegido en el servidor» | Mientras se usa, está descifrado en memoria |
| «Si pierdo la clave, soporte la recupera» | Si está bien hecho, los datos se perdieron |

## ✅ Comprueba que lo entendiste

1. ¿Por qué una sustitución con 2^88 claves es débil y AES con 2^128 no?
2. Un proveedor no revela su algoritmo «por seguridad». ¿Qué le preguntarías?
3. ¿Qué dos problemas prácticos impiden usar siempre la libreta de un solo uso?

[← Semana](../README.md) · [Siguiente: Modos y autenticación →](02-modos-y-autenticacion.md)
