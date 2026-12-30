# 🎭 Ejercicio 03: CSRF

**Tiempo**: 60 minutos · **Archivo**: `banco.py`

Un sitio ajeno mueve dinero de tu cuenta sin conocer tu clave. Lo detienes con tres defensas y ves qué aporta cada una.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-09/2-ejercicios/03-csrf
python banco.py
```

| Sitio | Dirección |
| --- | --- |
| Banco | <http://localhost:5000> |
| Atacante | <http://127.0.0.1:5001> |

Respeta las direcciones: para el navegador, `localhost` y `127.0.0.1` son **sitios distintos**, y de eso trata el ejercicio. Usa Chrome, Edge o Firefox.

## Paso 1: Un enlace

Entra al banco como Ana. En otra pestaña abre <http://127.0.0.1:5001/enlace> y haz clic en «Ver premio».

**Responde**: ¿qué pasó con el saldo? ¿Qué mandó tu navegador sin que lo pidieras?

## Paso 2: Un formulario invisible

Abre <http://127.0.0.1:5001/formulario>. Esta vez no hace falta ni un clic.

**Responde**: el atacante no conoce la cookie de Ana. ¿Por qué no la necesita? En la terminal, ¿qué dice `Sec-Fetch-Site`? Compáralo con una transferencia hecha desde el banco.

## Paso 3: Los GET no cambian nada

Deja solo `POST` en la ruta. Reinicia, entra de nuevo y repite los pasos 1 y 2.

**Responde**: ¿cuál ataque se detuvo y cuál no?

## Paso 4: SameSite

Cambia `"None"` por `"Lax"`. Antes de probar, predice: ¿se detiene el formulario? ¿Y se habría detenido el enlace del paso 1?

Prueba el paso 2.

**Responde**: ¿qué respuesta da el banco y por qué?

## Paso 5: Token

`SameSite` depende del navegador y no cubre a los subdominios. Agrega el token:

1. En `login`: `session["csrf"] = secrets.token_urlsafe(32)`
2. En el formulario del banco: `<input type="hidden" name="csrf" value="{{ session.csrf }}">`
3. En `transfer`: compara `request.form.get("csrf", "")` con `session["csrf"]` usando `secrets.compare_digest` y responde 403 si no coincide.

Para comprobar que funciona **por sí solo**, vuelve a poner `"None"` de forma temporal y repite el paso 2. Debe dar 403. Comprueba también que Ana puede transferir desde el banco. Al final deja `"Lax"`.

**Responde**: ¿por qué la página del atacante no puede leer el token del formulario del banco? ¿Qué falla de la semana sí se lo permitiría?

## ✅ Al terminar

- [ ] Los dos ataques fallan
- [ ] Ana puede transferir
- [ ] Explico qué detiene cada defensa por separado

[← XSS](../02-xss/README.md) · [Proyecto →](../../3-proyecto/README.md)
