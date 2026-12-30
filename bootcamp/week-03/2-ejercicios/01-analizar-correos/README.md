# 📧 Ejercicio 01: Analizar correos

**Tiempo**: 75 minutos · **Archivos**: `inspect_mail.py`, `muestras/`

Clasificas cuatro correos con evidencia, no con intuición.

> Las muestras son inventadas. Los dominios `.example` no existen y el adjunto es un texto inofensivo.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-03/2-ejercicios/01-analizar-correos
```

## Paso 1: Primera impresión

Mira solo remitente, asunto y cuerpo, como los verías en el teléfono:

```bash
grep -hE '^(From|Subject)|<p>' muestras/*.eml
```

Anota para cada uno: ¿confías?, ¿qué te pide?, ¿qué palanca usa?

## Paso 2: Mira los encabezados

```bash
python inspect_mail.py muestras/*.eml
```

Compara con tus notas.

**Responde**: en `b-validacion.eml`, SPF dice `pass`. ¿De qué dominio es ese `pass`? Mira `Return-Path`.

## Paso 3: Neutraliza las direcciones

`defang` está incompleta. Haz que `https://sitio.example/a` se convierta en `hxxps://sitio[.]example/a`. Comprueba:

```bash
python -c "from inspect_mail import defang; print(defang('https://sitio.example/a'))"
```

## Paso 4: Avisa del desvío de respuestas

Después de calcular `sender` y `reply`, agrega un aviso cuando exista `Reply-To` y su dominio sea distinto. Debe aparecer solo en `b-validacion.eml`.

## Paso 5: El caso difícil

`c-proveedor.eml` tiene todo en verde y no trae enlaces ni adjuntos.

**Responde**:

1. ¿Qué detalle del dominio lo delata?
2. ¿Por qué SPF, DKIM y DMARC dicen `pass`?
3. Si el dominio fuera el auténtico porque robaron el correo del proveedor, ¿qué te protegería?

## Paso 6: Dictamen

| Muestra | Veredicto | Señal más fuerte | Qué harías |
| --- | --- | --- | --- |
| a-boletin | | | |
| b-validacion | | | |
| c-proveedor | | | |
| d-factura | | | |

## ✅ Al terminar

- [ ] `defang` produce el resultado esperado
- [ ] El aviso de `Reply-To` aparece solo donde corresponde
- [ ] Cada veredicto cita una señal concreta

[← Teoría](../../1-teoria/04-reportar-y-responder.md) · [Siguiente: Dominios parecidos →](../02-dominios-parecidos/README.md)
