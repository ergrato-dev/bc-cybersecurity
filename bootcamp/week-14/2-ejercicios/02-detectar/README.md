# 🚨 Ejercicio 02: Detectar

**Tiempo**: 85 minutos · **Archivos**: `generar.py`, `umbral.py`

Tienes 4.600 líneas de un servidor web. En ellas hay dos ataques, un monitor mal configurado y una persona olvidadiza.

```bash
docker compose -f labs/compose.yaml run --rm lab
cp -r week-14/2-ejercicios/02-detectar ~/det && cd ~/det
python generar.py
head -3 acceso.log
```

## Paso 1: Lo normal primero

```bash
awk '{print $9}' acceso.log | sort | uniq -c | sort -rn
awk '{print $1}' acceso.log | sort | uniq -c | sort -rn | head -5
```

`$9` es el código de respuesta y `$1`, la IP.

**Responde**: ¿cuántas peticiones hace un visitante normal en el día? ¿Qué IP se sale de lo común? ¿Todas son sospechosas?

## Paso 2: Los 404

```bash
awk '$9 == 404 {print $1}' acceso.log | sort | uniq -c | sort -rn | head -4
grep 203.0.113.77 acceso.log | awk '{print $7}' | sort | uniq -c
grep 203.0.113.77 acceso.log | grep -v ' 404 '
```

**Responde**: ¿qué buscaba? ¿Qué cambia con el resultado del último comando? ¿Es un evento, una alerta o un incidente?

## Paso 3: Los inicios de sesión

Escribe tú el comando que cuente las respuestas 401 por IP. Luego mira cómo terminó cada una:

```bash
grep 198.51.100.23 acceso.log | tail -2
grep 192.0.2.33 acceso.log | grep login | tail -2
```

**Responde**: ambas acabaron con un 302, que aquí significa que entraron. ¿Qué tres diferencias distinguen el ataque del olvido?

## Paso 4: Un umbral

Completa `alerts` y ejecuta `python umbral.py`.

**Responde**:

1. ¿Con qué umbral obtienes la mejor combinación?
2. ¿Por qué el monitor propio causa una falsa alarma con umbral 12? ¿Subirías el umbral, lo excluirías o corregirías el monitor?
3. El atacante lee tu regla. ¿Cómo la evita? ¿Qué regla de comportamiento sería más difícil de evitar?

## Paso 5: Escribir la alerta

Completa la ficha para la regla de contraseñas:

| Campo | |
| --- | --- |
| Nombre | |
| Qué detecta | |
| Condición y ventana de tiempo | |
| Falsas alarmas esperadas | |
| Primer paso de quien la reciba | |
| Urgencia | |

## Paso 6: Un señuelo

**Responde**: ¿qué ruta falsa agregarías a este sitio para detectar al primer atacante en su primera petición?

## ✅ Al terminar

- [ ] Encontré ambos ataques y cómo terminaron
- [ ] `umbral.py` muestra precisión y cobertura
- [ ] La ficha dice qué hacer al recibir la alerta

[← Registrar](../01-registrar/README.md) · [Siguiente: Recuperar →](../03-recuperar/README.md)
