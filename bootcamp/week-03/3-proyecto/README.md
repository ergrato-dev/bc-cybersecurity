# 🧭 Proyecto: Triaje de mensajes sospechosos

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-03-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio recibe reportes de correos sospechosos. Construyes una herramienta que los ordena por riesgo y explica **por qué**, y un procedimiento de una página para quienes trabajan ahí.

La herramienta ayuda a decidir qué revisar primero. No decide si alguien es culpable ni reemplaza a la persona.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `triage.py` | Lectura del correo lista; señales por completar |
| `test_triage.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `procedimiento.md` | Plantilla de una página |

Copia la carpeta a tu repositorio. Solo se necesita la biblioteca estándar de Python 3.12 o superior.

```bash
python -m unittest -v
python triage.py muestras/*.eml
```

## Incremento 1: señales de identidad

Cada función devuelve una señal o `None`.

| Función | Se activa cuando | Peso |
| --- | --- | ---: |
| `auth_signal` | DMARC dice `fail` | 3 |
| `reply_to_signal` | El dueño de `Reply-To` es distinto al de `From` | 2 |
| `lookalike_signal` | El remitente imita a un dominio de confianza | 4 |
| `link_signal` | El texto de un enlace muestra un dominio y el destino es de otro dueño | 4 |

Además, cambia `TRUSTED` por **al menos tres dominios ficticios de tu dominio**, terminados en `.example`: tu organización, un proveedor y una entidad con la que trata.

**Se entrega cuando** pasa la clase `TestIdentidad`.

## Incremento 2: contenido, nivel y procedimiento

1. **`attachment_signal`** (peso 4): el nombre termina en una extensión de `DANGEROUS`.
2. **`urgency_signal`** (peso 1): aparece alguna expresión de `URGENCY`. Agrega al menos cinco propias de tu dominio.
3. **`level`**: suma los pesos. Desde 5 es `"alto"`, desde 2 es `"medio"` y menos de 2 es `"bajo"`.
4. **Dos muestras propias** en `muestras/`: una legítima y una sospechosa, creíbles para tu dominio. Usa solo dominios `.example` y nombres inventados. Son archivos de prueba: **no se envían a nadie**.
5. **Una prueba propia** en `test_triage.py`.
6. **`procedimiento.md`**: una página que entienda alguien sin conocimientos técnicos.

**Se entrega cuando** pasan todas las pruebas y tus dos muestras reciben el nivel esperado.

## Qué debes poder explicar

- Por qué la urgencia pesa 1 y la imitación pesa 4.
- Un correo peligroso que tu herramienta marcaría «bajo», y qué lo detendría.
- Por qué «bajo» no se debe mostrar como «seguro».

En la sustentación recibirás una muestra nueva y tendrás que predecir su nivel antes de ejecutar.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `triage.py`, `test_triage.py`, `muestras/` y `procedimiento.md`
- [ ] Todas las pruebas pasan
- [ ] No hay correos reales, nombres reales ni direcciones reales
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-analizar-correos/README.md) · [Semana](../README.md)
