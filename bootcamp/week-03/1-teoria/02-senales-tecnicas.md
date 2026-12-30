# 📧 Señales técnicas de un correo

## 🎯 Objetivos

- Separar lo que un correo **dice** de lo que se puede **comprobar**.
- Interpretar SPF, DKIM y DMARC sin exagerar lo que garantizan.
- Leer una dirección web de derecha a izquierda.

## 1. El remitente es un texto

Un correo se parece a una carta. El nombre que figura en la hoja lo escribe quien la envía, y nadie lo comprueba al echarla al buzón.

| Encabezado | Qué indica | ¿Es fiable? |
| --- | --- | --- |
| `From` | Lo que ves como remitente | Solo si DMARC lo respalda |
| `Reply-To` | A dónde irá tu respuesta | Compáralo con `From` |
| `Return-Path` | A dónde van los rebotes | Es lo que valida SPF |
| `Received` | Servidores por los que pasó | Solo los que añadió tu proveedor |
| `Authentication-Results` | Resultado de las comprobaciones | Solo si lo escribió tu propio servidor |

En el teléfono suele verse únicamente el **nombre** visible. `"Banco Andino" <aviso@correo-masivo.example>` aparece como «Banco Andino».

## 2. SPF, DKIM y DMARC

| Mecanismo | Pregunta que responde | Cómo |
| --- | --- | --- |
| SPF (RFC 7208) | ¿Este servidor puede enviar por ese dominio? | Lista de servidores en el DNS |
| DKIM (RFC 6376) | ¿El mensaje fue firmado por el dominio y no cambió? | Firma digital; clave pública en el DNS |
| DMARC (RFC 9989) | ¿Lo comprobado coincide con el `From` que ve la persona? | Política del dominio: vigilar, cuarentena o rechazar |

DMARC es la pieza que une. SPF puede pasar para `correo-masivo.example` mientras el `From` dice `banco-andino.example`. Sin **alineación** entre ambos, SPF en verde no significa nada para quien lee.

La especificación de DMARC se renovó: RFC 9989 reemplazó a RFC 7489, que muchas guías todavía citan.

![Qué comprueba cada mecanismo](../0-assets/02-spf-dkim-dmarc.svg)

### Lo que NO garantizan

**«DMARC: pass» significa que el correo sí viene de ese dominio. No significa que el dominio sea honesto.** Quien registra `banco-andino-seguro.example` puede configurar los tres a la perfección. Por eso se necesita la siguiente comprobación.

## 3. Leer una dirección

```text
https://banco-andino.example.portal-pagos.example/ingreso?x=1
```

¿De quién es? Se lee **de derecha a izquierda**, desde la primera barra después de `https://`:

1. `example` es el dominio de nivel superior.
2. `portal-pagos` es lo que alguien registró. **Este es el dueño.**
3. `banco-andino.example`, a la izquierda, son subdominios que el dueño inventa libremente.

Hay sufijos de dos partes, como `com.co`: en `tienda.com.co`, el dueño es `tienda.com.co`. La lista completa se mantiene en la Public Suffix List.

Trucos frecuentes:

| Truco | Ejemplo | Defensa |
| --- | --- | --- |
| Cambio de letra | `banc0-andino` | Comparar con los dominios conocidos |
| Letras que se confunden | `rnercado` por `mercado` | Leer despacio; normalizar |
| Letras de otro alfabeto | `аndino` con «а» cirílica | Ver la forma `xn--` |
| Palabra agregada | `banco-andino-soporte` | El dominio real es otro |
| Texto distinto del enlace | Se lee un sitio y apunta a otro | Ver el destino antes de abrir |
| Acortador o QR | `corto.example/a1` | Entrar escribiendo la dirección |

El **candado** del navegador indica que la conexión está cifrada, no que el sitio sea legítimo. Los sitios falsos también lo tienen.

## 4. Adjuntos

- **Ejecutables y scripts** (`.exe`, `.js`, `.scr`) y **doble extensión** (`factura.pdf.exe`).
- **Comprimidos con contraseña** escrita en el mensaje: la clave impide que el antivirus los revise.
- **Documentos que piden habilitar macros**.
- **HTML adjunto** que abre un formulario falso desde tu propio equipo.

No abras el adjunto para «ver si es malo». Repórtalo.

## 5. Una rutina de dos minutos

1. ¿Esperaba este mensaje? ¿Qué me pide?
2. ¿Quién es el dueño real del dominio del remitente y del enlace?
3. `Reply-To` y `From`, ¿coinciden?
4. ¿Qué dice `Authentication-Results`?
5. Si hay duda, **otro canal**: escribo la dirección yo mismo o llamo a un número que ya tenía.

## ✅ Comprueba que lo entendiste

1. ¿Quién es el dueño de `soporte.tienda.example.ayuda.com.co`?
2. SPF pasa y DMARC falla. ¿Qué ocurrió probablemente?
3. ¿Por qué un correo con las tres comprobaciones en verde puede ser phishing?

[← Ingeniería social](01-ingenieria-social.md) · [Siguiente: Fraude con IA →](03-fraude-con-ia.md)
