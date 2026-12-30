# ✍️ Ejercicio 02: Firmas

**Tiempo**: 60 minutos · **Archivo**: `updater.py` · **Herramienta**: `openssl`

Firmas un documento y luego corriges un instalador que verifica mal.

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p /tmp/firmas && cd /tmp/firmas
```

## Paso 1: Firma y verifica

```bash
openssl genpkey -algorithm ed25519 -out ana.key
openssl pkey -in ana.key -pubout -out ana.pub
printf 'Acta 14: se aprueba la compra' > acta.txt
openssl pkeyutl -sign -inkey ana.key -rawin -in acta.txt -out acta.sig
openssl pkeyutl -verify -pubin -inkey ana.pub -rawin -in acta.txt -sigfile acta.sig
```

**Responde**: ¿cuáles archivos le envías a Luis? ¿Cuál no sale nunca de tu equipo?

## Paso 2: Altera

Predice y ejecuta:

```bash
printf 'Acta 14: se rechaza la compra' > falsa.txt
openssl pkeyutl -verify -pubin -inkey ana.pub -rawin -in falsa.txt -sigfile acta.sig
```

**Responde**: ¿podrías copiar la firma de un acta a otra, como se hace con una imagen escaneada?

## Paso 3: Ejecuta el instalador

```bash
cd /work/week-06/2-ejercicios/02-firmas
python updater.py
```

Instala los cuatro paquetes. Solo el primero es legítimo.

## Paso 4: No ignores el error

Reemplaza `pass` por el rechazo indicado. ¿Cuál caso se corrige?

**Responde**: ¿por qué el caso 3 sigue pasando si su firma no es del fabricante?

## Paso 5: ¿De quién es la clave?

Verifica con `TRUSTED` en lugar de la clave que viene en el paquete.

**Responde**: ¿por qué se puede confiar en `TRUSTED`? ¿Qué se debe proteger entonces?

## Paso 6: Firma válida, contenido viejo

El caso 4 lo firmó el fabricante de verdad, hace tiempo. Agrega la comprobación. Resultado esperado:

```text
1. Auténtica:         INSTALADO: mejoras
2. Alterada:          RECHAZADO: firma inválida
3. Firmada por otro:  RECHAZADO: firma inválida
4. Versión vieja:     RECHAZADO: versión antigua
```

**Responde**: ¿para qué querría un atacante instalar una versión auténtica del fabricante?

## ✅ Al terminar

- [ ] Firmé y verifiqué con `openssl`
- [ ] Los cuatro casos dan el resultado esperado
- [ ] Explico cada falla con mis palabras

[← RSA y Diffie-Hellman](../01-rsa-y-diffie-hellman/README.md) · [Siguiente: Una CA propia →](../03-ca-propia/README.md)
