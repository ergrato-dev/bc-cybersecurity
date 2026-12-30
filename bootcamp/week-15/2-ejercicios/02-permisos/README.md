# ☁️ Ejercicio 02: Permisos

**Tiempo**: 55 minutos · **Archivos**: `politica.py`, `politicas.json`

Programas el evaluador de permisos de una nube inventada y encuentras las políticas peligrosas. No necesitas una cuenta en ningún proveedor.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-15/2-ejercicios/02-permisos
cat politicas.json
```

## Paso 1: Predecir

Responde sí o no a las siete preguntas que aparecen en `politica.py`, leyendo solo `politicas.json`.

## Paso 2: Evaluar

Completa `allowed` y ejecuta `python politica.py`. Compara con tus respuestas.

**Responde**: ¿por qué `respaldo` no puede borrar sus propias copias? Relaciónalo con el ransomware de la semana 14.

## Paso 3: El asterisco

**Responde**: mañana se crea el almacén `nomina/`. ¿Qué roles pueden leerlo, sin que nadie cambie nada?

## Paso 4: Avisos

Completa `risks`. Para saber si una declaración permite una acción de `ESCALATION`, reutiliza `matches` con el recurso `"x"`.

**Responde**: `soporte` no tiene ningún `"Action": "*"`. Describe, en dos pasos, cómo se convierte en administrador.

## Paso 5: Corregir

Reescribe `temporal`. El programa que la usa hace solo esto: lee `pedidos/`, y escribe en `informes/ventas/`. Agrega dos preguntas a la lista que demuestren que funciona y una que demuestre que ya no puede borrar.

**Responde**: ¿cómo averiguarías qué permisos usa de verdad un programa que lleva dos años en producción?

## ✅ Al terminar

- [ ] Las siete respuestas son correctas
- [ ] `risks` marca `temporal` y `soporte`
- [ ] La política corregida permite solo lo necesario

[← Contenedores](../01-contenedores/README.md) · [Siguiente: Asistente →](../03-asistente/README.md)
