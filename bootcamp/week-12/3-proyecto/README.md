# 📋 Proyecto: Inventario y plan de correcciones

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-12-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

Mañana se publica una falla grave en una biblioteca conocida. La organización de tu dominio quiere saber en un minuto si la usa, y qué debe corregir primero. Construyes una herramienta que lee un archivo de bloqueo, produce el SBOM, encuentra fallas conocidas y detiene la publicación si hay algo urgente.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `inventario.py` | Herramienta por completar |
| `uv.lock` | Archivo de bloqueo real, con versiones viejas |
| `avisos.json` | Fallas reales, para trabajar sin internet |
| `excepciones.json` | Una excepción vigente y una vencida |
| `test_inventario.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `plan.md` | Plantilla del plan |

Copia la carpeta a `bootcamp/week-12/3-proyecto/mi-entrega/`, que Git ignora:

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-12/3-proyecto/mi-entrega
python -m unittest -v
python inventario.py uv.lock
```

## Incremento 1: el inventario

1. **`read_lock`**: devuelve los paquetes ajenos y marca cuáles son directos.
2. **`sbom`**: documento CycloneDX 1.6 con nombre, versión y `purl`.
3. **`is_affected`**: decide si una versión cae en los rangos. Cuidado: `1.26.4` es **anterior** a `1.26.17`, y como texto parece lo contrario.

**Se entrega cuando** pasan `TestInventario` y `TestVersiones`.

## Incremento 2: la decisión

1. **`deadline`**: la regla de plazos de la teoría.
2. **`is_excepted`**: una excepción sirve solo si coincide y **no ha vencido**.
3. **`main`**: termina con código 1 si queda alguna falla sin excepción con plazo de 7 días o menos. Así se detiene un proceso de CI.
4. **`plan.md`**, para tu dominio: tres acciones, una excepción justificada y el proceso de actualización que propones.
5. **Una prueba propia.**

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué comparar versiones como texto oculta fallas.
- Qué diferencia hay entre una dependencia directa y una transitiva al corregir.
- Por qué tu herramienta no reemplaza a Trivy o `uv audit`. Mira qué versiones no sabe comparar.

En la sustentación se te pedirá agregar un aviso nuevo y predecir la salida antes de ejecutar.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `sbom.json` generado y `plan.md`
- [ ] Todas las pruebas pasan
- [ ] `plan.md` no revela sistemas reales de ninguna organización
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-puntuar/README.md) · [Semana](../README.md)
