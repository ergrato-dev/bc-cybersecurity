# 🏛️ Ejercicio 03: Una CA propia

**Tiempo**: 75 minutos · **Herramienta**: `openssl`

Montas una autoridad de certificación, emites un certificado y provocas los errores que ves en el navegador.

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p /tmp/ca && cd /tmp/ca
```

> No instales esta raíz en tu navegador ni en tu sistema. Todo el ejercicio funciona sin hacerlo.

## Paso 1: La raíz

```bash
openssl req -x509 -newkey ed25519 -noenc -keyout raiz.key -out raiz.crt -days 3650 \
  -subj "/CN=CA de practica" -addext "keyUsage=critical,keyCertSign,cRLSign"
openssl x509 -in raiz.crt -noout -subject -issuer -dates -ext basicConstraints
```

**Responde**: ¿por qué emisor y sujeto son iguales? ¿Qué permite `CA:TRUE`?

## Paso 2: La solicitud del servidor

El servidor crea su clave y una **solicitud** (CSR). La clave privada no se envía a la CA.

```bash
openssl req -new -newkey ed25519 -noenc -keyout tienda.key -out tienda.csr -subj "/CN=tienda.example"
openssl req -in tienda.csr -noout -text | head -12
```

**Responde**: ¿qué contiene la solicitud? ¿Para qué la firma el servidor con su propia clave?

## Paso 3: La CA emite

```bash
printf 'subjectAltName=DNS:tienda.example\nbasicConstraints=critical,CA:FALSE\nextendedKeyUsage=serverAuth\n' > tienda.ext
openssl x509 -req -in tienda.csr -CA raiz.crt -CAkey raiz.key -days 47 -extfile tienda.ext -out tienda.crt
openssl verify -CAfile raiz.crt -verify_hostname tienda.example tienda.crt
```

**Responde**: ¿qué comprobaste **tú**, como CA, antes de firmar? ¿Qué comprueba Let's Encrypt?

## Paso 4: Provoca los errores

Antes de cada comando, predice el motivo del rechazo.

```bash
# A. Nombre distinto
openssl verify -CAfile raiz.crt -verify_hostname banco.example tienda.crt

# B. Raíz desconocida
openssl req -x509 -newkey ed25519 -noenc -keyout otra.key -out otra.crt -days 30 -subj "/CN=Otra CA"
openssl verify -CAfile otra.crt tienda.crt

# C. Vencido: se verifica con una fecha 60 días adelante
openssl verify -CAfile raiz.crt -attime $(( $(date +%s) + 60*86400 )) tienda.crt
```

| Caso | Mensaje de OpenSSL | Qué vería una persona en el navegador |
| --- | --- | --- |
| A | | |
| B | | |
| C | | |

## Paso 5: ¿Y si la tienda emite certificados?

La tienda tiene un certificado válido y su clave. Intenta firmar uno para el banco:

```bash
openssl req -new -newkey ed25519 -noenc -keyout banco.key -out banco.csr -subj "/CN=banco.example"
printf 'subjectAltName=DNS:banco.example\n' > banco.ext
openssl x509 -req -in banco.csr -CA tienda.crt -CAkey tienda.key -days 30 -extfile banco.ext -out banco.crt
openssl verify -CAfile raiz.crt -untrusted tienda.crt banco.crt
```

La firma se crea sin problema, pero la verificación falla.

**Responde**: ¿qué campo de `tienda.crt` lo impidió? ¿Qué ocurriría en internet si los navegadores no lo comprobaran?

## Paso 6: Certificados reales

En el navegador, abre un sitio que uses y mira su certificado (candado o ícono junto a la dirección). Anota emisor, nombres incluidos, fechas y cuántos certificados tiene la cadena.

Busca tu institución en [crt.sh](https://crt.sh/).

**Responde**: ¿qué subdominios aparecen? ¿Qué le sirve eso a un atacante y qué le sirve a la institución?

## ✅ Al terminar

- [ ] Mi CA emitió un certificado que verifica
- [ ] Reproduje y expliqué los tres errores
- [ ] Explico por qué un certificado final no puede emitir otros

[← Firmas](../02-firmas/README.md) · [Proyecto →](../../3-proyecto/README.md)
