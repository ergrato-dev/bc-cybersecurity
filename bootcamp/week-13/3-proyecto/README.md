# 🔏 Proyecto: Privacidad desde el diseño

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-13-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio guarda datos de sus clientes y quiere cumplir la Ley 1581. Recibe solicitudes de «¿qué tienen de mí?» y «borren mis datos», y las responde a mano. Además quiere publicar estadísticas sin exponer a nadie. Programas esas funciones y escribes la política que las respalda.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `privacidad.py` | Funciones por completar |
| `esquema.sql`, `datos.sql` | Tablas y datos inventados |
| `test_privacidad.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `politica.md` | Plantilla de la política de tratamiento |

Copia la carpeta a `bootcamp/week-13/3-proyecto/mi-entrega/`, que Git ignora:

```bash
docker compose -f labs/web.compose.yaml run --rm web
cd week-13/3-proyecto/mi-entrega
python -m unittest -v
```

## Incremento 1: los derechos

1. **Traduce** a tu dominio `datos.sql`: conserva tablas, columnas, identificadores, correos, municipios y fechas; cambia nombres y conceptos.
2. **`authorize`, `revoke`, `recipients`**: la autorización queda registrada por finalidad y versión del texto, y al revocarla **no se borra**: es la prueba de lo que ocurrió.
3. **`export`**: todo lo que se guarda de una persona, para responder una consulta.
4. **`erase`**: elimina a la persona y conserva sus compras **sin** vínculo, por la obligación contable. O se hace todo, o nada.

**Se entrega cuando** pasa `TestDerechos`.

## Incremento 2: minimizar y publicar

1. **`purge`**: elimina las compras anteriores a una fecha.
2. **`pseudonym`**: identificador estable con HMAC, para entregar datos a otra área.
3. **`statistics`**: personas por municipio y década de nacimiento, sin mostrar grupos menores que `k`.
4. **`politica.md`** completa para tu dominio.
5. **Una prueba propia.**

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué se guarda la versión del texto aceptado.
- Por qué `erase` necesita una transacción.
- Si los datos con `pseudonym` siguen siendo personales, y por qué.

En la sustentación se te pedirá agregar un campo a la tabla `titulares` e indicar **todo** lo que cambia: comentario, exportación, política y plazo.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `politica.md`
- [ ] Todas las pruebas pasan
- [ ] Los datos son inventados
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-rastreo/README.md) · [Semana](../README.md)
