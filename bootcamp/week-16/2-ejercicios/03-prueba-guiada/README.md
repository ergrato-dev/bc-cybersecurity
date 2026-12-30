# 🔎 Ejercicio 03: Prueba guiada

**Tiempo**: 60 minutos · **Archivo**: `objetivo.py`

Haces una prueba pequeña de principio a fin sobre una aplicación de práctica. **No leas `objetivo.py`** hasta el paso 5: en una prueba real no lo tendrías.

> ⚖️ **Alcance**: solo `http://localhost:5000`, dentro del laboratorio, durante este ejercicio.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-16/2-ejercicios/03-prueba-guiada
python objetivo.py > /tmp/objetivo.log 2>&1 &
sleep 1
nota() { echo "$(date -u +%H:%M:%S) $*" | tee -a /tmp/bitacora.txt; "$@"; }
```

`nota` ejecuta un comando y deja la hora en tu bitácora.

## Paso 1: Reconocer

```bash
nota curl -si http://localhost:5000/
nota curl -s http://localhost:5000/robots.txt
```

**Responde**: ¿qué tecnología revela la respuesta? ¿Qué cabeceras de seguridad de la semana 09 faltan? ¿Por qué `robots.txt` no es un control de acceso?

## Paso 2: Seguir la pista

Visita la ruta que `robots.txt` pide no visitar.

**Responde**: ves nombres de archivos con datos de socios. ¿Los descargarías? ¿Qué evidencia basta?

## Paso 3: Comprobar permisos

Eres `ana`, y el préstamo 41 es tuyo:

```bash
nota curl -s -H 'X-Usuario: ana' http://localhost:5000/prestamos/41
nota curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/prestamos/41
```

Escribe tú la petición que comprueba si puedes ver el de otra persona. Haz **una** sola.

## Paso 4: Comprobar la salida

```bash
nota curl -s 'http://localhost:5000/buscar?q=<i>prueba</i>'
```

**Responde**: ¿por qué una etiqueta inofensiva como `<i>` ya demuestra la falla? ¿Qué ventaja tiene sobre algo más agresivo?

## Paso 5: Causa

Ahora abre `objetivo.py` y ubica la línea responsable de cada hallazgo. Corrige las tres, reinicia con `kill $!; sleep 1; python objetivo.py > /tmp/objetivo.log 2>&1 &` y repite las pruebas.

## Paso 6: Informar

Escribe **un** hallazgo completo, con las ocho partes de la teoría 02. Intercámbialo con otra persona: debe poder repetirlo sin preguntarte nada.

**Responde**: ¿en qué orden corregirías los tres y por qué?

## ✅ Al terminar

- [ ] Tres hallazgos con evidencia mínima
- [ ] Una bitácora con horas
- [ ] Alguien repitió mi hallazgo leyendo solo lo que escribí

[← CTF](../02-ctf/README.md) · [Proyecto final →](../../3-proyecto/README.md)
