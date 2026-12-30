# 🎓 Proyecto final: Entregar un sistema en el que se pueda confiar

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-16-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio está a punto de publicar su sistema de solicitudes. Funciona, y nadie revisó su seguridad. Eres la última persona que lo mira antes de que salga: lo corriges, lo pruebas como lo haría un atacante y entregas un informe para quien decide.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `sistema.py` | API completa, funcional e insegura |
| `esquema.sql` | Tablas |
| `test_sistema.py` | `TestFunciona` pasa desde el inicio; `TestSeguridad` no. No las modifiques: agrega las tuyas al final |
| `informe.md` | Plantilla del informe |

Copia la carpeta a `bootcamp/week-16/3-proyecto/mi-entrega/`, que Git ignora:

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-16/3-proyecto/mi-entrega
python -m unittest -v
```

> A diferencia de otras semanas, aquí **no hay TODO**. Las pruebas que fallan dicen qué se espera; encontrar dónde y cómo corregirlo es el proyecto. Puedes reutilizar tu código de las semanas 02 a 15.

## Incremento 1: corregir

Lleva `TestSeguridad` a verde **sin romper** `TestFunciona`. Sugerencia de orden, por riesgo:

| Prioridad | Prueba | Semana |
| ---: | --- | :---: |
| 1 | `test_busqueda_sin_inyeccion`, `test_registro_no_elige_rol` | 09, 10 |
| 2 | `test_solicitud_ajena`, `test_sesion_impredecible`, `test_sesion_vence` | 10, 02 |
| 3 | `test_claves_con_argon2`, `test_pagina_escapada` | 02, 09 |
| 4 | `test_limite_de_intentos`, `test_auditoria` | 10, 14 |
| 5 | `test_error_generico`, `test_mis_datos`, `test_cabeceras`, `test_mismo_mensaje` | 10, 13, 09, 02 |

Haz un commit por corrección, con un mensaje que diga qué riesgo cierra.

**Se entrega cuando** pasan `TestFunciona` y `TestSeguridad`. Si no alcanzas todas, entrega las que tengas y explica el riesgo de las demás en el informe.

## Incremento 2: probar e informar

1. **Tu propia prueba de intrusión**, con el sistema corregido y dentro del laboratorio. Queda **al menos una falla que ninguna prueba detecta**. Encuéntrala, escribe la prueba que la demuestra y corrígela.
2. **`informe.md`** para tu dominio: resumen, tres hallazgos completos, lo que resistió y el riesgo que queda.

**Se entrega cuando** tu prueba falla con el código anterior y pasa con el corregido.

## Sustentación

Diez minutos, con la estructura de la [teoría 04](../1-teoria/04-integrar-y-sustentar.md). Incluye:

- una falla **antes y después**, en vivo;
- un cambio pequeño que se te pide en el momento;
- un reto del CTF, resuelto desde cero o explicado paso a paso.

## Qué debes poder explicar

- El camino de un dato de tu dominio, desde que se escribe hasta que se borra.
- Por qué corregiste en ese orden.
- Qué atacarías ahora si fueras otra persona.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `informe.md`
- [ ] Un commit por corrección
- [ ] Todas las pruebas pasan, incluida la mía
- [ ] Los datos son inventados
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-alcance/README.md) · [Semana](../README.md)
