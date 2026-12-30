# 🕵️ Ejercicio 02: Verificar de verdad

**Tiempo**: 60 minutos · **Archivo**: `cliente.py`

Un programa cifra su conexión y aun así entrega la contraseña a un impostor. Lo corriges por etapas.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-08/2-ejercicios/02-verificar-de-verdad
```

## Paso 1: Predice

Lee `client_context` y los tres casos al final del archivo. ¿Cuáles servidores recibirán la clave?

## Paso 2: Ejecuta

```bash
python cliente.py
```

**Responde**: la conexión estaba cifrada en los tres casos. ¿Qué garantía faltó?

## Paso 3: Confía solo en tu CA

Reemplaza la línea de `CERT_NONE` por dos: `context.verify_mode = ssl.CERT_REQUIRED` y `context.load_verify_locations(ca_file)`.

**Responde**: ¿cuál caso se corrigió? ¿Por qué el otro sigue pasando, si su certificado es auténtico?

## Paso 4: Comprueba el nombre

Elimina la línea `check_hostname = False`. Solo el caso 1 debe entregar la clave.

**Responde**: una empresa tiene 200 equipos con certificado de su CA interna y uno está comprometido. ¿Qué podría hacer si los clientes no comprobaran el nombre?

## Paso 5: La forma corta

Reemplaza el cuerpo de la función por:

```python
return ssl.create_default_context(cafile=ca_file)
```

El resultado debe ser igual.

**Responde**: ¿por qué conviene usar los valores por defecto de la biblioteca en lugar de configurar cada opción?

## Paso 6: Busca el problema en código

```bash
cat > /tmp/ejemplos.txt <<'EOF'
curl -k https://pagos.example/cobrar
requests.post(url, json=datos, verify=False)
fetch(url, { agent: new https.Agent({ rejectUnauthorized: false }) })
requests.get(url, verify="/etc/ssl/ca-interna.pem")
sslmode=require
sslmode=verify-full
EOF
grep -nE 'curl .*(-k|--insecure)|verify=False|rejectUnauthorized: *false|sslmode=(disable|allow|prefer|require)' /tmp/ejemplos.txt
```

**Responde**: en PostgreSQL, `sslmode=require` cifra. ¿Por qué aparece en la búsqueda? ¿Qué hace `verify-full`?

Ejecuta el mismo `grep -rnE` en un proyecto tuyo y anota si encontraste algo.

## ✅ Al terminar

- [ ] Solo el servidor legítimo recibe la clave
- [ ] Explico la diferencia entre los casos 2 y 3
- [ ] Revisé un proyecto propio

[← Espiar HTTP y HTTPS](../01-espiar-http-y-https/README.md) · [Siguiente: Poscuántica →](../03-poscuantica/README.md)
