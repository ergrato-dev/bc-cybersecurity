# 🛂 Proyecto: Una API con permisos

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-10-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio abre su sistema a una aplicación móvil. La API ya autentica con tokens, pero cualquier persona con sesión puede ver y cambiar todo. Escribes la política de permisos, la aplicas en cada ruta y agregas los controles que toda API necesita.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `policy.py` | Política de permisos por completar |
| `app.py` | API por asegurar |
| `esquema.sql`, `datos.sql` | Tablas y datos inventados |
| `test_api.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Copia la carpeta a `bootcamp/week-10/3-proyecto/mi-entrega/`, que Git ignora. Desde la raíz del repositorio:

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-10/3-proyecto/mi-entrega
python -m unittest -v
```

## Las reglas

| | Ver propio | Ver ajeno | Editar propio | Editar ajeno | Eliminar |
| --- | :---: | :---: | :---: | :---: | :---: |
| **cliente** | ✅ | ❌ | solo si está `abierto` | ❌ | ❌ |
| **empleado** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **admin** | ✅ | ✅ | ✅ | ✅ | ✅ |

| | Campos que ve | Campos que edita |
| --- | --- | --- |
| **cliente** | todos menos `nota_interna` | `titulo` |
| **empleado**, **admin** | todos | `titulo`, `estado`, `nota_interna` |

Un rol o una acción desconocidos **nunca** tienen permiso.

## Incremento 1: la política

1. En `decisiones.md`, traduce la tabla a tu dominio: qué es un registro, quién es cliente y quién empleado. Cambia `datos.sql` y conserva nombres de tablas, columnas, roles e identificadores.
2. **`policy.py`**: completa `can`, `visible_fields` y `editable_fields`.
3. **`app.py`**: usa la política en las cuatro rutas. Lo que no se puede ver responde 404; lo que se ve y no se puede cambiar, 403.

**Se entrega cuando** pasan `TestPolitica` y `TestRutas`.

## Incremento 2: los controles

1. **Campos**: la respuesta solo lleva los visibles. Un campo no editable se rechaza con 400 y no se cambia **nada**.
2. **Límite**: más de 30 peticiones por minuto de un usuario responden 429, sin afectar a los demás.
3. **Auditoría**: cada decisión sobre un registro queda en la tabla `auditoria`, permitida o no.
4. **Fallar cerrado**: si la política lanza un error, nadie obtiene datos ni detalles.
5. **Una prueba propia** con un abuso de tu dominio.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué la política está en un archivo aparte y no en cada ruta.
- Qué diferencia hay entre 401, 403 y 404 en esta API.
- Qué le falta al límite si la API corre en tres servidores.

En la sustentación se te pedirá agregar una regla —por ejemplo, un rol nuevo— con su prueba.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] Los datos son inventados
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-control-de-acceso/README.md) · [Semana](../README.md)
