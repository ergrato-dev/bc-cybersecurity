# 💽 Ejercicio 03: Archivos y discos

**Tiempo**: 75 minutos · **Herramientas**: `openssl`, `gpg`, `cryptsetup`

Cifras archivos con herramientas reales, alteras uno sin conocer la clave y abres por dentro un disco cifrado.

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p /tmp/practica && cd /tmp/practica
```

> Trabajas en `/tmp`, que se borra al salir. Las contraseñas aparecen en los comandos **solo porque son de práctica**: en la vida real quedarían en el historial.

## Paso 1: Cifra con OpenSSL

```bash
printf 'cuenta: ahorros valor: 100000000' > orden.txt
openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -pass pass:practica -in orden.txt -out orden.enc
xxd orden.enc
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -pass pass:practica -in orden.enc
```

**Responde**: ¿qué dicen los primeros 8 bytes? ¿Qué son los 8 siguientes y por qué no son secretos?

## Paso 2: Altera sin la clave

CBC no autentica. El byte 23 del cifrado influye en el primer dígito del valor. Cámbialo sin conocer la contraseña:

```bash
python - <<'EOF'
data = bytearray(open("orden.enc", "rb").read())
data[23] ^= ord("1") ^ ord("9")
open("alterado.enc", "wb").write(data)
EOF
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -pass pass:practica -in alterado.enc | xxd
```

Mira la columna derecha: el valor ahora empieza por 9 y **no hubo error**. El primer bloque quedó ilegible: es el costo del cambio.

**Responde**: ¿por qué el atacante necesitaba conocer el formato del archivo? ¿Qué modo habría rechazado el cambio?

## Paso 3: Cifra con GPG

```bash
export GNUPGHOME=/tmp/gnupg && mkdir -m 700 -p "$GNUPGHOME"
gpg --batch --pinentry-mode loopback --passphrase practica --symmetric --cipher-algo AES256 orden.txt
gpg --batch --pinentry-mode loopback --passphrase practica --decrypt orden.txt.gpg
```

Altera un byte del final y vuelve a descifrar:

```bash
python - <<'EOF'
data = bytearray(open("orden.txt.gpg", "rb").read())
data[-5] ^= 1
open("alterado.gpg", "wb").write(data)
EOF
gpg --batch --pinentry-mode loopback --passphrase practica --decrypt alterado.gpg
echo "código de salida: $?"
```

**Responde**: ¿qué hizo GPG que OpenSSL no? ¿Por qué un script debe revisar el código de salida antes de usar el resultado?

## Paso 4: Un disco cifrado dentro de un archivo

LUKS es el cifrado de disco de Linux. Aquí el «disco» es un archivo de 32 MiB:

```bash
truncate -s 32M disco.img
printf 'clave de practica' | cryptsetup luksFormat --batch-mode --type luks2 --pbkdf-memory 65536 --key-file - disco.img
cryptsetup luksDump disco.img
```

Ubica en la salida: el cifrado (`aes-xts-plain64`), los **Keyslots** y la función `argon2id`.

> Abrir el disco para usarlo exige privilegios que este contenedor no tiene, a propósito. Para estudiar su estructura no hacen falta.

## Paso 5: Una segunda puerta

```bash
printf 'clave de practica' > vieja.key
printf 'codigo de recuperacion' > nueva.key
cryptsetup luksAddKey --batch-mode --pbkdf-memory 65536 --key-file vieja.key disco.img nueva.key
cryptsetup luksDump disco.img | grep -A1 'luks2'
cryptsetup open --test-passphrase --key-file nueva.key disco.img && echo "la segunda clave abre"
cryptsetup luksKillSlot --batch-mode --key-file nueva.key disco.img 0
cryptsetup open --test-passphrase --key-file vieja.key disco.img || echo "la primera ya no abre"
```

**Responde**:

1. Agregaste y retiraste contraseñas sin volver a cifrar el disco. Explícalo con DEK y KEK.
2. ¿Qué pasaría si se daña la cabecera del disco? ¿Qué respaldarías?

## ✅ Al terminar

- [ ] Cambié el valor de la orden sin conocer la clave
- [ ] Comparé el comportamiento de OpenSSL y GPG
- [ ] Identifico los keyslots y los relaciono con el cifrado de sobre

[← GCM y el nonce](../02-gcm-y-nonce/README.md) · [Proyecto →](../../3-proyecto/README.md)
