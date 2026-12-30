# 📱 MFA y códigos temporales

## 🎯 Objetivos

- Explicar cómo dos equipos sin conexión calculan el mismo código.
- Comparar métodos de MFA según los ataques que resisten.
- Diseñar la recuperación sin abrir una puerta trasera.

## 1. El código que cambia cada 30 segundos

Tu aplicación autenticadora funciona en modo avión. No recibe el código: lo **calcula**. El servidor hace la misma cuenta y compara.

Ambos comparten dos cosas: un **secreto**, entregado una sola vez con el código QR, y **la hora**. El algoritmo se llama TOTP (RFC 6238):

1. **Contador**: segundos desde 1970 divididos entre 30, sin decimales.
2. **HMAC**: se mezcla el contador con el secreto. Sin el secreto, el resultado es impredecible.
3. **Truncado**: se toman 4 bytes del resultado, en una posición que indica el último byte.
4. **Módulo**: se conservan los últimos 6 dígitos.

![Cálculo de un código TOTP](../0-assets/04-totp.svg)

Por ahora trata HMAC como una caja que mezcla mensaje y secreto. La abrirás en la semana 04.

### Detalles que rompen implementaciones

- **Reloj desfasado.** Se acepta también el intervalo anterior y el siguiente. Más tolerancia da más tiempo al atacante.
- **Reutilización.** Un código vale 30 segundos, pero debe servir **una sola vez**. RFC 6238 exige rechazar el segundo uso.
- **Sin límite de intentos.** Seis dígitos son un millón de opciones. Sin freno, un programa las recorre.
- **El secreto en el servidor.** Hay que poder leerlo para calcular, así que no se guarda con hash: se cifra.

## 2. No todos los métodos resisten lo mismo

| Método | Robo de clave | SIM swap | Phishing en tiempo real | Fatiga |
| --- | :---: | :---: | :---: | :---: |
| SMS | ✅ | ❌ | ❌ | ✅ |
| TOTP | ✅ | ✅ | ❌ | ✅ |
| Notificación «Aprobar» | ✅ | ✅ | ❌ | ❌ |
| Notificación con número | ✅ | ✅ | ❌ | Mejora |
| Passkey o llave de seguridad | ✅ | ✅ | ✅ | ✅ |

- **SIM swap**: alguien convence al operador de pasar tu número a otra SIM y recibe tus mensajes. NIST clasifica como **restringido** el uso de la red telefónica para este fin.
- **Phishing en tiempo real**: el sitio falso te pide el código y lo usa de inmediato en el verdadero. Los 30 segundos alcanzan.
- **Fatiga de MFA**: el atacante, que ya tiene tu clave, envía notificaciones hasta que aceptas por cansancio.

**Cualquier MFA es mejor que ninguno.** Si solo hay SMS, actívalo. Pero si puedes elegir, elige hacia abajo en la tabla.

### Caso: Uber, 2022

Un atacante consiguió la contraseña de un contratista y le envió solicitudes de aprobación repetidas. Luego le escribió haciéndose pasar por soporte técnico. La persona aprobó una. Dentro, el atacante encontró credenciales con privilegios altos en un script.

Fallaron tres capas: la notificación sin contexto, la persona bajo presión y los secretos guardados en texto claro.

## 3. Códigos de recuperación

Son claves de un solo uso para cuando pierdes el dispositivo. Bien hechos:

- se generan al azar, no a partir de tus datos;
- se muestran **una vez** y se guardan con hash, como una contraseña;
- cada uno se invalida al usarse;
- su uso genera un aviso al dueño.

Para ti: guárdalos fuera del teléfono. Si están en el mismo equipo que perdiste, no sirven.

## 4. Frenar sin castigar al usuario

Un límite de intentos equilibrado:

- **retraso creciente** en vez de bloqueo permanente. El bloqueo permanente deja que cualquiera te saque de tu cuenta fallando a propósito;
- conteo por cuenta **y** por origen;
- mensaje de error igual para usuario inexistente, clave incorrecta o código incorrecto;
- registro de cada fallo, sin guardar la clave escrita. La gente a veces escribe su contraseña en el campo de usuario.

## ✅ Comprueba que lo entendiste

1. ¿Por qué TOTP falla si el reloj del servidor está cinco minutos atrasado?
2. Alguien roba la base de datos con los secretos TOTP sin cifrar. ¿Qué puede hacer?
3. ¿Por qué el mensaje «código incorrecto» le da información a un atacante?

[← Contraseñas y gestores](02-contrasenas-y-gestores.md) · [Siguiente: Passkeys →](04-passkeys.md)
