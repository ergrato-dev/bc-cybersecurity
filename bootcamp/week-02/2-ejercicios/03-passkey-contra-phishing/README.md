# 🪪 Ejercicio 03: Passkey contra phishing

**Tiempo**: 75 minutos · **Archivo**: `passkey_demo.py`

Simulas un banco, un dispositivo y un sitio falso. El servidor tiene dos comprobaciones ausentes. Las agregas y ves qué ataque frena cada una.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-02/2-ejercicios/03-passkey-contra-phishing
```

> La biblioteca `cryptography` hace las firmas. Es una **simulación** para estudiar: en un sistema real se usa una biblioteca de WebAuthn mantenida.

## Paso 1: Lee antes de ejecutar

Ubica en el código:

- dónde está la clave privada y si algún método la devuelve;
- quién escribe el `origin` en los datos firmados;
- qué guarda el servidor de cada usuario.

## Paso 2: Ejecuta y observa los errores

```bash
python passkey_demo.py
```

```text
1. Inicio normal:       ACEPTADO
2. Phishing:            No hay passkey para https://banc0.example
3. Origen equivocado:   ACEPTADO
4. Firma repetida:      ACEPTADO
5. Mensaje alterado:    RECHAZADO: firma inválida
```

Los casos 3 y 4 **no deberían aceptarse**.

**Responde**: en el caso 2, ¿quién detuvo el ataque: la persona, el dispositivo o el servidor?

## Paso 3: Comprueba el origen

En `login`, agrega la comprobación. Si el origen no coincide, devuelve `"RECHAZADO: origen incorrecto"`. Ejecuta: el caso 3 debe cambiar.

**Responde**: la firma del caso 3 es auténtica. ¿Por qué hay que rechazarla igual?

## Paso 4: Un solo uso

Agrega la línea que retira el desafío de `pending` cuando ya se usó. Ejecuta: el caso 4 debe decir `RECHAZADO: desafío desconocido`.

**Responde**: ¿qué podría hacer alguien que capturó la firma si esta línea faltara?

## Paso 5: Rompe y repara

Cambia `secrets.token_urlsafe(32)` por el texto fijo `"hola"`. Ejecuta y mira el caso 4.

**Responde**: ¿sigue rechazándose? Ahora imagina que el banco emite otro desafío `"hola"` para un inicio nuevo: ¿serviría la firma vieja? Restaura la línea.

## Paso 6: Pruébalo de verdad

Si tu dispositivo lo permite, abre [webauthn.io](https://webauthn.io/), registra un usuario inventado y entra con tu huella o PIN. Relaciona cada pantalla con un paso del código. Después borra esa passkey en los ajustes de tu dispositivo.

## ✅ Al terminar

- [ ] Los casos 2 a 5 se rechazan y el 1 se acepta
- [ ] Puedo decir qué ataque frena cada comprobación
- [ ] Restauré el desafío aleatorio

[← Construir un TOTP](../02-construir-totp/README.md) · [Proyecto →](../../3-proyecto/README.md)
