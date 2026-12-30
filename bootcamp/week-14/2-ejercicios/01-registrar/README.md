# 📓 Ejercicio 01: Registrar

**Tiempo**: 60 minutos · **Archivo**: `registrar.py`

Un registro guarda contraseñas, permite inventar entradas y no se puede analizar. Lo corriges.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-14/2-ejercicios/01-registrar
```

## Paso 1: Lo que no debería estar

```bash
python registrar.py ana clave-de-laboratori 192.0.2.10
python registrar.py ana clave-de-laboratorio 192.0.2.10
cat /tmp/acceso.log
```

**Responde**: ¿quién más en una organización puede leer los registros? ¿Qué aprende de la línea del intento fallido?

## Paso 2: Una entrada inventada

El nombre de usuario puede traer un salto de línea:

```bash
python registrar.py $'eva\n2026-01-01T03:00:00+00:00 login usuario=ana clave=x ip=198.51.100.7 resultado=exito' x 203.0.113.9
cat /tmp/acceso.log
```

**Responde**: ¿qué parece haber ocurrido? ¿Para qué le serviría esto a un atacante?

## Paso 3: Estructura

Reescribe `record` con `json.dumps` y los campos `momento`, `ip`, `usuario`, `accion` y `resultado`. Repite los pasos 1 y 2:

```bash
rm /tmp/acceso.log
```

Cada intento debe ocupar **una** línea. Compruébalo:

```bash
python -c "import json; [print(json.loads(line)) for line in open('/tmp/acceso.log')]"
```

**Responde**: ¿en qué se convirtió el salto de línea? ¿Por qué quitarlo «a mano» es peor idea que usar JSON?

## Paso 4: El campo equivocado

A veces alguien escribe la contraseña en el campo de **usuario**. Queda registrada, aunque ya no guardes `password`.

Cambia `record` para que, si el usuario no existe en `PASSWORDS`, se registre `"(desconocido)"`.

**Responde**: ¿qué información útil para detectar un ataque perdiste con este cambio? ¿Con qué función de la semana 13 conservarías parte de ella?

## Paso 5: Diseñar

Escribe los campos que registrarías para tres eventos de tu dominio: un acceso negado, una exportación y un cambio de rol. Marca cuáles son datos personales y cuánto tiempo los guardarías.

## ✅ Al terminar

- [ ] No hay contraseñas en el registro
- [ ] El salto de línea no crea entradas
- [ ] Cada línea es JSON válido

[← Teoría](../../1-teoria/04-recuperar-y-aprender.md) · [Siguiente: Detectar →](../02-detectar/README.md)
