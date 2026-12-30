# 👀 Ejercicio 01: Espiar HTTP y HTTPS

**Tiempo**: 75 minutos · **Archivos**: `espia.py`, `sitio.py` · **Herramientas**: `curl`, `openssl`

Te pones en medio de tu propia conexión y comparas lo que se ve con y sin TLS.

> ⚖️ El espía solo escucha en tu contenedor. Hacer esto con el tráfico de otras personas es delito.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-08/2-ejercicios/01-espiar-http-y-https
```

## Paso 1: Prepara el sitio

```bash
mkdir -p /tmp/sitio
openssl req -x509 -newkey ed25519 -noenc -keyout /tmp/sitio/sitio.key -out /tmp/sitio/sitio.crt \
  -days 30 -subj "/CN=banco.example" -addext "subjectAltName=DNS:banco.example"
python sitio.py &
python espia.py 9000 8000 >> /tmp/http.log &
python espia.py 9443 8443 >> /tmp/https.log &
sleep 1
```

## Paso 2: HTTP

Predice qué verá el espía. Luego:

```bash
curl -s -d 'usuario=ana&clave=canta-lento' http://127.0.0.1:9000/entrar
cat /tmp/http.log
```

**Responde**: además de la clave, ¿qué otro dato permite entrar a la cuenta de Ana? ¿Durante cuánto tiempo?

## Paso 3: HTTPS

`--resolve` hace que `banco.example` apunte a tu contenedor y `--cacert` indica en quién confiar:

```bash
curl -s -d 'usuario=ana&clave=canta-lento' --cacert /tmp/sitio/sitio.crt \
  --resolve banco.example:9443:127.0.0.1 https://banco.example:9443/entrar
cat /tmp/https.log
```

**Responde**: busca `banco.example` en el registro. ¿Por qué aparece? ¿Qué más puedes deducir sin leer el contenido?

## Paso 4: Qué se negoció

```bash
openssl s_client -connect 127.0.0.1:8443 -servername banco.example -CAfile /tmp/sitio/sitio.crt \
  -brief </dev/null
```

Anota versión, conjunto de cifrado y grupo de intercambio (`Negotiated TLS1.3 group`).

Repite con `-tls1_2`. Después intenta una versión retirada:

```bash
openssl s_client -connect 127.0.0.1:8443 -tls1_1 -brief </dev/null
```

**Responde**: ¿se conectó la última? ¿Quién lo impidió, el cliente, el servidor o ambos? ¿Cómo lo averiguarías?

## Paso 5: ¿Se nota el tamaño?

El espía vio pasar el primer mensaje del cliente. Compara su tamaño con y sin intercambio poscuántico:

```bash
for grupo in X25519 X25519MLKEM768; do
  : > /tmp/https.log
  openssl s_client -connect 127.0.0.1:9443 -servername banco.example -groups $grupo -brief </dev/null 2>/dev/null
  sleep 0.5
  echo "$grupo: $(grep -m1 cliente /tmp/https.log | cut -d. -f1)"
done
```

**Responde**: ¿cuántos bytes agrega? Compáralo con el tamaño de la clave pública de ML-KEM-768 en la teoría 03.

Al terminar, cierra los programas:

```bash
kill %1 %2 %3
```

## ✅ Al terminar

- [ ] Vi una clave y una cookie en HTTP
- [ ] Identifiqué lo que TLS no oculta
- [ ] Expliqué la diferencia de tamaño

[← Teoría](../../1-teoria/04-planear-la-migracion.md) · [Siguiente: Verificar de verdad →](../02-verificar-de-verdad/README.md)
