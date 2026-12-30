# 🗄️ Proyecto: Credenciales e integridad

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-04-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

El sistema de tu dominio guarda contraseñas con SHA-256 sin sal, heredado de una versión anterior. Además, nadie sabría si alguien alterara sus archivos importantes. Corriges ambos problemas con dos módulos pequeños.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `credential_store.py` | Almacén de contraseñas por completar |
| `manifest.py` | Control de integridad por completar |
| `test_project.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Necesitas `argon2-cffi`, que ya está en el [entorno de prácticas](../../../labs/README.md). Copia los archivos a `bootcamp/week-04/3-proyecto/mi-entrega/`, que Git ignora, y trabaja desde ahí:

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-04/3-proyecto/mi-entrega
python -m unittest -v
```

Al final, copia tu trabajo a tu repositorio de entregas.

## Incremento 1: el almacén

`CredentialStore` guarda, para cada usuario, un esquema y un hash:

| Esquema | Contenido |
| --- | --- |
| `sha256` | Heredado: SHA-256 hexadecimal sin sal |
| `argon2-sha256` | Envuelto: Argon2id del hash heredado |
| `argon2` | Actual: Argon2id de la contraseña |

1. **`register`**: guarda con esquema `argon2`. Rechaza un usuario existente con `ValueError`.
2. **`wrap_legacy`**: convierte todos los `sha256` en `argon2-sha256` sin conocer las contraseñas. Devuelve cuántos convirtió.
3. **`verify`**: acepta `argon2` y `argon2-sha256`. Un `sha256` sin envolver se **rechaza**. Si un usuario envuelto acierta, pasa a `argon2`. Si los parámetros cambiaron, recalcula.

**Se entrega cuando** pasa la clase `TestStore`.

## Incremento 2: la integridad

Un **manifiesto** es la lista de archivos con su SHA-256, protegida con un HMAC.

1. **`build`**: recorre la carpeta y devuelve el manifiesto con su código.
2. **`check`**: primero comprueba el HMAC y lanza `ValueError` si no coincide. Después informa archivos modificados, agregados y eliminados.
3. **`decisiones.md`**: completa la plantilla con mediciones de tu equipo y archivos de tu dominio.
4. **Una prueba propia** en `test_project.py`.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué `wrap_legacy` protege a quienes nunca vuelven a entrar.
- Por qué el HMAC se comprueba antes de leer la lista.
- Qué ocurre si el atacante también obtiene la clave del manifiesto.

En la sustentación se te pedirá alterar un archivo o un parámetro y predecir el resultado.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `credential_store.py`, `manifest.py`, `test_project.py` y `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] No hay contraseñas, claves ni usuarios reales
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-avalancha-y-colisiones/README.md) · [Semana](../README.md)
