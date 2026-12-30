# 🧭 Ejercicio 01: Alcance

**Tiempo**: 45 minutos · **Archivos**: `alcance.json`, `alcance.py`

Lees un acuerdo de prueba, encuentras lo que le falta y programas una comprobación que evita salirse de él.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-16/2-ejercicios/01-alcance
cat alcance.json
```

## Paso 1: Leer

**Responde**: ¿puedes probar `www.catalogo.example`? ¿Y `192.0.2.40`? ¿Cuántas direcciones tiene `192.0.2.0/27`?

## Paso 2: Lo que falta

La Biblioteca aloja `catalogo.example` en los servidores de otra empresa.

**Responde**: nombra **tres** vacíos de este acuerdo que preguntarías antes de empezar. Mira la lista de la teoría 01.

## Paso 3: Programar

Completa `authorized`. Las fechas traen zona horaria: Python las compara bien si usas `datetime.fromisoformat` también para `inicio` y `fin`.

```bash
python alcance.py
```

Todas las líneas deben decir `bien`.

**Responde**: ¿por qué se revisan primero las exclusiones? ¿Con qué regla de la semana 15 coincide?

## Paso 4: Una hora

El último caso, `12:00:00+00:00`, está autorizado.

**Responde**: ¿qué hora es en Colombia? La ventana dice de 1 a 5 de la mañana. ¿Qué interpreta el programa y qué quiso decir probablemente el cliente? ¿Cómo lo resolverías: con código o con una pregunta?

## Paso 5: Situaciones

Decide y justifica en una frase:

1. Desde un equipo incluido alcanzas `192.0.2.10`, y parece vulnerable.
2. Encuentras una carpeta con historias clínicas reales.
3. Descubres señales de que **otra persona** ya entró.
4. Un amigo te pide «mirar» la página de su competencia.

## ✅ Al terminar

- [ ] Los diez casos dicen `bien`
- [ ] Encontré tres vacíos y la ambigüedad del horario
- [ ] Sé cuándo detenerme y llamar

[← Teoría](../../1-teoria/04-integrar-y-sustentar.md) · [Siguiente: CTF →](../02-ctf/README.md)
