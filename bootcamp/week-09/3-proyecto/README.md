# 🚪 Proyecto: Cerrar las puertas

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-09-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

Heredas la aplicación web de tu dominio: guarda registros, permite buscarlos y cada persona ve los suyos. Funciona, y tiene fallas de inyección SQL, XSS y CSRF. Las encuentras, las corriges y dejas pruebas para que no vuelvan.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `app.py` | Aplicación vulnerable |
| `templates/` | Páginas de la aplicación |
| `esquema.sql`, `datos.sql` | Tablas y datos inventados |
| `test_app.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `hallazgos.md` | Plantilla del informe |

Copia **la carpeta completa** a `bootcamp/week-09/3-proyecto/mi-entrega/`, que Git ignora. Desde la raíz del repositorio:

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-09/3-proyecto/mi-entrega
python -m unittest -v
python app.py
```

La aplicación queda en <http://localhost:5000>. Usuaria: `ana`; clave: `canta lento perro azul`.

## Antes de corregir: adapta y busca

1. Cambia `datos.sql` y los textos de las páginas a tu dominio: por ejemplo, «registros» son citas o préstamos. **No cambies** nombres de tablas, columnas ni rutas: las pruebas los usan.
2. Recorre `app.py` y `templates/` de sumidero a fuente. Anota cada falla en `hallazgos.md` **antes** de tocar el código, con la entrada que la demuestra.

## Incremento 1: la base de datos

1. Corrige las inyecciones SQL. Hay más de una, y una es de **segundo orden**.
2. Los errores de la base no se muestran al visitante.
3. Completa los comentarios que faltan en `esquema.sql`: toda tabla y columna dice qué guarda.

**Se entrega cuando** pasan `TestInyeccion` y `TestEsquema`, y `hallazgos.md` tiene las fallas de inyección.

## Incremento 2: el navegador

1. Corrige los XSS en su origen.
2. Protege las acciones contra CSRF: solo POST, token en un campo llamado `csrf` y cookie `SameSite=Lax` y `HttpOnly`.
3. Agrega una CSP que no permita scripts en línea.
4. **Una prueba propia** de un abuso de tu dominio, que falle en la versión original.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- El recorrido de un dato desde el formulario hasta la consulta, antes y después.
- Por qué el nombre de usuario, que sale de la sesión, también era peligroso.
- Qué defensa sigue en pie si alguien vuelve a escribir `|safe`.

En la sustentación se te pedirá introducir una falla y predecir qué prueba la detecta.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `hallazgos.md`
- [ ] Todas las pruebas pasan
- [ ] Los datos son inventados
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-inyeccion-sql/README.md) · [Semana](../README.md)
