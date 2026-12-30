# 🪪 Passkeys

## 🎯 Objetivos

- Explicar el registro y el inicio de sesión con passkeys.
- Demostrar por qué resisten el phishing.
- Decidir entre passkey sincronizada y ligada al dispositivo.

## 1. La idea: nada que robar

Con una contraseña, tú y el servidor comparten un secreto. Si alguien engaña a cualquiera de los dos, lo obtiene.

Una **passkey** es un par de claves relacionadas:

- la **privada** se queda en tu dispositivo y nunca se envía;
- la **pública** se entrega al servidor. No es secreta: solo sirve para comprobar firmas.

Si roban la base de datos del servidor, se llevan claves públicas. No permiten entrar a ninguna parte.

La matemática de estas claves se estudia en la semana 06. Hoy basta una propiedad: **lo que firma la privada, cualquiera lo comprueba con la pública, y nadie puede firmar sin la privada**.

## 2. Registro e inicio de sesión

El estándar se llama **WebAuthn** (W3C) y forma parte de FIDO2.

**Registro**

1. El servidor envía un **desafío**: un número aleatorio de un solo uso.
2. Tu dispositivo te pide huella, rostro o PIN y crea un par de claves **para ese dominio**.
3. Devuelve la clave pública. El servidor la guarda.

**Inicio de sesión**

1. El servidor envía un desafío nuevo.
2. Tu dispositivo busca la passkey de ese dominio y te pide confirmar.
3. Firma el desafío junto con el **origen**: la dirección real que ve el navegador.
4. El servidor comprueba firma, desafío y origen.

![Inicio de sesión con passkey y el intento de phishing](../0-assets/01-passkey-vs-phishing.svg)

## 3. Por qué el phishing no funciona

El atacante copia tu banco en `banc0.example` y te convence de entrar. ¿Qué pasa?

- **El navegador**, no tú, comprueba el dominio. Para `banc0.example` no existe ninguna passkey, así que no ofrece nada.
- Aunque lograra una firma, esta incluiría el origen `https://banc0.example`. El banco la rechaza.
- Aunque capturara una firma válida, el desafío es de un solo uso. Repetirla no sirve.

La diferencia de fondo: con TOTP, **la persona** decide si el sitio es legítimo. Con passkeys, lo decide **el protocolo**. Las personas se cansan y se distraen; el protocolo no.

> **Límite**: una passkey no protege si el equipo tiene malware que roba la sesión ya iniciada, ni si la recuperación de la cuenta sigue siendo un SMS.

## 4. Sincronizada o ligada al dispositivo

| | Sincronizada | Ligada al dispositivo |
| --- | --- | --- |
| Dónde vive | Gestor de tu sistema, copiada entre tus equipos | Una llave física o un chip |
| Si pierdes el equipo | La recuperas con tu cuenta | Necesitas otra llave registrada |
| Depende de | La seguridad de esa cuenta en la nube | El objeto físico |
| Nivel NIST | Hasta AAL2 | Puede llegar a AAL3 |
| Para quién | La mayoría de usuarios | Administradores, periodistas, cuentas críticas |

Con llaves físicas, registra siempre **dos** y guarda una en otro lugar.

## 5. Adoptarlas en un sistema propio

- **No escribas WebAuthn desde cero.** Usa una biblioteca mantenida. En el ejercicio lo simulas para entenderlo, no para producción.
- Ofrécelas **junto** al método actual y explica cómo recuperar la cuenta.
- Permite registrar varias y mostrar cuándo se usó cada una.
- Verifica origen, desafío y que no se reutilice. Omitir uno solo elimina la protección.

## ✅ Comprueba que lo entendiste

1. ¿Qué obtiene un atacante que roba la tabla de claves públicas?
2. Un compañero dice: «mi huella viaja al servidor». Corrígelo.
3. ¿Por qué el desafío debe ser aleatorio y de un solo uso?

[← MFA y códigos temporales](03-mfa-y-totp.md) · [Ejercicios →](../2-ejercicios/01-fuerza-y-filtraciones/README.md)
