# 📶 Ejercicio 01: WPA2 sin conexión

**Tiempo**: 60 minutos · **Archivo**: `wpa.py`

Simulas el saludo de WPA2 en memoria y compruebas por qué la contraseña es la única defensa.

> ⚖️ El ejercicio no toca ninguna red. Capturar o atacar el Wi-Fi de otra persona sin autorización es delito, aunque sea «para probar».

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-07/2-ejercicios/01-wpa2
```

## Paso 1: Qué viaja

Lee `handshake`. Haz dos listas: lo que ve cualquiera al alcance y lo que nunca se transmite.

## Paso 2: Ejecuta

```bash
python wpa.py
```

El ataque no encuentra nada: está incompleto.

**Responde**: la última línea muestra la misma contraseña en dos redes. ¿Qué función cumple el nombre de la red? ¿Por qué conviene cambiar el que viene de fábrica?

## Paso 3: Completa el ataque

En `attack`, calcula `make_pmk` y `make_mic` con los valores capturados y compara. Debe encontrar `futbol2026`.

**Responde**: ¿en qué momento necesitó el atacante estar cerca del router?

## Paso 4: Otra contraseña

```bash
python wpa.py mascota1999
python wpa.py "canta lento perro azul"
```

Con el tiempo del segundo caso, calcula cuántas candidatas por segundo prueba **tu equipo**. Una tarjeta gráfica alcanza del orden de un millón por segundo.

**Responde**: ¿cuánto tardaría una tarjeta con todas las claves de 8 dígitos? ¿Y con 16 letras y números al azar, unas 2^95? 

## Paso 5: WPA3

**Responde**: en WPA3 cada intento exige hablar con el punto de acceso. ¿Por qué eso cambia todo, aunque la contraseña sea la misma? ¿Qué pasa con un teléfono viejo en modo mixto?

## Paso 6: Tu casa

Revisa la configuración de tu router, si tienes permiso, o la información que muestra tu teléfono sobre la red. Anota protocolo, si hay red de invitados y si la clave de administración es la de fábrica. **No escribas el nombre de tu red ni sus claves en la entrega.**

## ✅ Al terminar

- [ ] El ataque recupera `futbol2026` y no la frase
- [ ] Calculé tiempos con mis mediciones
- [ ] Tengo una mejora concreta para mi red

[← Teoría](../../1-teoria/04-dns-seguro.md) · [Siguiente: SSH →](../02-ssh/README.md)
