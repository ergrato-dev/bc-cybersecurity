# ⚙️ Ejercicio 03: SSRF y errores

**Tiempo**: 60 minutos · **Archivo**: `vista.py`

Usas un servidor para leer lo que está detrás del firewall y corriges un permiso que se abre cuando falla.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-10/2-ejercicios/03-ssrf-y-errores
python vista.py > /tmp/vista.log 2>&1 &
sleep 1
ver() { curl -s -G http://localhost:5000/vista --data-urlencode "url=$1"; }
```

`ver` pide la vista previa de una dirección. El catálogo, en el puerto 5003, representa un sitio externo permitido. El servicio del puerto 5002 es interno: desde tu navegador, <http://localhost:5002> no abre.

## Paso 1: Pide por mí

```bash
ver http://127.0.0.1:5003/producto
ver http://127.0.0.1:5002/
ver file:///etc/passwd | head -3
```

**Responde**: ¿quién hizo la petición al servicio interno? ¿Por qué el firewall de la semana 07 no la detendría?

## Paso 2: Lista de prohibidos

Agrega antes de `urlopen`:

```python
if "127.0.0.1:5002" in url or "localhost" in url or not url.startswith("http"):
    abort(403)
```

Reinicia con `kill $!; sleep 1; python vista.py > /tmp/vista.log 2>&1 &` y prueba:

```bash
ver http://127.0.0.1:5002/
ver http://127.1:5002/
ver http://2130706433:5002/
```

**Responde**: ¿cuáles pasaron? ¿Cuántas formas más tendrías que prohibir?

## Paso 3: Lista cerrada

Reemplaza esa condición por una que solo acepte direcciones que empiecen por `ALLOWED`. Comprueba que el producto funciona y las tres anteriores no.

**Responde**: `ALLOWED` termina en `/`. ¿Qué dirección maliciosa pasaría si no la tuviera? Pista: en `http://sitio.example@otro.example/`, el destino es `otro.example`.

## Paso 4: El rodeo

```bash
ver 'http://127.0.0.1:5003/ir?a=http://127.0.0.1:5002/'
```

La dirección es válida, y el sitio permitido te lleva adentro. Agrega una clase que no siga redirecciones:

```python
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None
```

Usa `urllib.request.build_opener(NoRedirect).open(url, timeout=3)` en lugar de `urlopen`.

**Responde**: la redirección abierta está en un sitio que no es tuyo. ¿Qué otra capa, fuera del código, te protegería?

## Paso 5: Fallar abierto

Predice las tres respuestas:

```bash
curl -s 'http://localhost:5000/panel?usuario=jefa'
curl -s 'http://localhost:5000/panel?usuario=ana'
curl -s 'http://localhost:5000/panel?usuario=nadie'
```

Corrige `is_admin` para que falle **cerrado**.

**Responde**: ¿cómo provocaría un atacante el error si los roles vinieran de otro servicio? Nombra un sistema de tu dominio que deba fallar abierto y justifícalo.

## ✅ Al terminar

- [ ] Los cinco intentos contra el servicio interno fallan
- [ ] El producto permitido sigue funcionando
- [ ] `nadie` recibe 403

[← Campos y límites](../02-campos-y-limites/README.md) · [Proyecto →](../../3-proyecto/README.md)
