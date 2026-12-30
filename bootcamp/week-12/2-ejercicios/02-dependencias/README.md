# 🔗 Ejercicio 02: Dependencias

**Tiempo**: 80 minutos · **Archivos**: `consultar.py`, `nombres.py`

Creas un proyecto con una dependencia vieja, la examinas, alteras el archivo de bloqueo y la actualizas.

> Las versiones viejas se **resuelven**, no se usan. Este ejercicio necesita internet para consultar PyPI y OSV.dev.

```bash
docker compose -f labs/compose.yaml run --rm lab
cp -r week-12/2-ejercicios/02-dependencias ~/dep && cd ~/dep
export UV_PROJECT_ENVIRONMENT=.venv
cat > pyproject.toml <<'EOF'
[project]
name = "tienda"
version = "1.0.0"
requires-python = ">=3.14"
dependencies = ["jinja2==3.1.4", "requests==2.31.0"]
EOF
uv lock
```

## Paso 1: Pediste dos

```bash
uv tree
```

**Responde**: ¿cuántos paquetes llegaron? ¿Cuáles son transitivos? Elige uno y averigua en <https://pypi.org> quién lo mantiene.

## Paso 2: El hash

```bash
grep -m1 -A1 'name = "jinja2"' uv.lock
grep -o 'jinja2-3.1.4-py3.*sha256:[0-9a-f]*' uv.lock
cp uv.lock original.lock
sed -i 's/sha256:[0-9a-f]\{8\}/sha256:00000000/g' uv.lock
uv sync --locked
```

Predice el resultado antes de ejecutar la última línea.

**Responde**: alteraste el archivo y no el paquete. ¿Por qué simula bien a un servidor que entrega un paquete cambiado? Si el paquete ya era malicioso **cuando** creaste el archivo, ¿ayuda el hash?

Restaura con `cp original.lock uv.lock`.

## Paso 3: Preguntar

```bash
python consultar.py uv.lock
```

**Responde**: elige una falla y ábrela en <https://osv.dev>. ¿Qué condición tendría que cumplir tu programa para verse afectado?

## Paso 4: Actualizar

```bash
sed -i 's/jinja2==3.1.4/jinja2==3.1.6/; s/requests==2.31.0/requests>=2.33/' pyproject.toml
uv lock --exclude-newer "7 days"
python consultar.py uv.lock
diff original.lock uv.lock | grep '^[<>] version'
```

**Responde**: ¿qué significa `--exclude-newer` y de qué protege? ¿En qué caso harías una excepción?

## Paso 5: Nombres parecidos

Completa `suspicious` y pruébala:

```bash
python nombres.py requests reqeusts urlib3 jinja flask-login python-crypto-utils-ai
```

**No instales** ninguno para comprobar.

**Responde**:

1. ¿Cuál es un aviso falso? ¿Cuál no se detecta y aun así da desconfianza?
2. Un asistente de IA te recomendó el último. ¿Por qué un atacante querría registrar justo ese nombre?
3. Escribe tres comprobaciones que harías antes de agregar un paquete desconocido.

## ✅ Al terminar

- [ ] La instalación con hash alterado falló
- [ ] `consultar.py` no muestra fallas en jinja2 ni requests
- [ ] `suspicious` detecta `reqeusts` y `urlib3`

[← Puntuar](../01-puntuar/README.md) · [Siguiente: Priorizar →](../03-priorizar/README.md)
