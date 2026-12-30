# 👣 Ejercicio 01: Rastreo

**Tiempo**: 65 minutos · **Archivo**: `rastreador.py`

Haces de rastreador. Sigues a una persona entre tres sitios, primero con una cookie y después sin ella.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-13/2-ejercicios/01-rastreo
python rastreador.py > /tmp/rastreo.log 2>&1 &
sleep 1
visitar() { curl -s -o /dev/null -A "$2" -H "Accept-Language: $3" -b "$1" -c "$1" -e "http://$4.example/" http://localhost:5001/pixel; }
```

`visitar` imita lo que hace un navegador al cargar el píxel: envía las cookies guardadas en un archivo (`-b` y `-c`) y la página de origen (`-e`). Usa `curl` para que el resultado no dependa de la protección de tu navegador.

## Paso 1: El píxel

```bash
curl -s http://localhost:5000/salud
```

**Responde**: ¿qué verías en pantalla al abrir esta página? ¿A qué servidor se conecta además del sitio?

## Paso 2: Dos personas

```bash
visitar /tmp/marta.txt "Firefox/140 Linux" es-CO noticias
visitar /tmp/marta.txt "Firefox/140 Linux" es-CO tienda
visitar /tmp/marta.txt "Firefox/140 Linux" es-CO salud
visitar /tmp/pedro.txt "Chrome/142 Windows" es-CO noticias
curl -s http://localhost:5001/perfiles
```

**Responde**: el rastreador no sabe cómo se llama Marta. ¿Qué puede deducir? ¿Qué haría falta para unir ese identificador con su nombre?

## Paso 3: Borrar cookies

Marta borra sus cookies y sigue navegando:

```bash
rm /tmp/marta.txt
visitar /tmp/marta.txt "Firefox/140 Linux" es-CO tienda
curl -s http://localhost:5001/perfiles
```

**Responde**: ¿cuántos perfiles con cookie tiene ahora?

## Paso 4: La huella

Completa `fingerprint`. Reinicia y repite los pasos 2 y 3:

```bash
kill $!; sleep 1; rm -f /tmp/marta.txt /tmp/pedro.txt
python rastreador.py > /tmp/rastreo.log 2>&1 &
```

**Responde**: borrar las cookies ¿sirvió esta vez? ¿Por qué no puedes borrar una huella?

## Paso 5: Parecerse

Llega Rosa, con el mismo navegador e idioma de Marta, y visita `salud`. Después Marta cambia su navegador a uno poco común:

```bash
visitar /tmp/rosa.txt "Firefox/140 Linux" es-CO salud
visitar /tmp/marta.txt "MiNavegadorSuperPrivado/1.0" es-CO tienda
curl -s http://localhost:5001/perfiles
```

**Responde**: ¿qué error comete el rastreador con Rosa? ¿Quién quedó más protegida: Rosa, que se parece a otra, o Marta, con un navegador único?

## Paso 6: En tu navegador

Abre un sitio de noticias que uses, con las herramientas de desarrollo en la pestaña **Red**. Cuenta a cuántos dominios distintos se conecta.

**Responde**: elige tres que no conozcas y averigua a qué empresa pertenecen. No inicies sesión para hacer esta prueba.

## ✅ Al terminar

- [ ] La huella une las visitas de Marta antes y después de borrar cookies
- [ ] Explico por qué parecerse a otros protege
- [ ] Conté los dominios de un sitio real

[← Teoría](../../1-teoria/04-ley-1581.md) · [Siguiente: Reidentificar →](../02-reidentificar/README.md)
