# 🔭 Proyecto: Auditor de TLS y plan poscuántico

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-08-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio publica un sitio y consume servicios de terceros. Nadie sabe cuándo vencen los certificados ni qué sistemas habrá que migrar. Construyes un auditor que revisa una conexión y un inventario que ordena la migración.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `tls_audit.py` | Auditor por completar |
| `migracion.py` | Priorizador por completar |
| `inventario.json` | Inventario de ejemplo, para reemplazar |
| `laboratorio.py` | Servidores de prueba. No lo modifiques |
| `test_project.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Copia los archivos a `bootcamp/week-08/3-proyecto/mi-entrega/`, que Git ignora, y trabaja en el [entorno de prácticas](../../../labs/README.md):

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-08/3-proyecto/mi-entrega
python -m unittest -v
```

## Incremento 1: el auditor

1. **`inspect`**: se conecta con verificación completa y devuelve un informe. Si el certificado no es confiable, lo **informa** en lugar de fallar, y **no envía ninguna petición**.
2. **`evaluate`**: convierte el informe en hallazgos, con las reglas del código.

Pruébalo con un sitio público, con una sola petición normal:

```bash
python tls_audit.py example.com
```

**Se entrega cuando** pasa la clase `TestAuditor`.

## Incremento 2: el plan

1. **`classify`**: decide si un elemento del inventario está vigente, si se puede planificar o si es urgente.
2. **`inventario.json`**: reemplaza el ejemplo por al menos 6 elementos de tu dominio, con tránsito, reposo y firmas.
3. **`decisiones.md`** y **una prueba propia**.

```bash
python migracion.py inventario.json 12
```

**Se entrega cuando** pasan todas las pruebas y tu inventario se puede ejecutar con dos horizontes distintos.

## Qué debes poder explicar

- Por qué `inspect` no desactiva la verificación para «ver más».
- Por qué una firma y un acuerdo de claves tienen distinta urgencia.
- Qué cambia en tu plan si el horizonte pasa de 12 a 25 años.

En la sustentación se te pedirá agregar un elemento al inventario y predecir su clasificación.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `tls_audit.py`, `migracion.py`, `inventario.json`, `test_project.py` y `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] El inventario es ficticio o tienes permiso: el de una organización real revela sus debilidades
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-espiar-http-y-https/README.md) · [Semana](../README.md)
