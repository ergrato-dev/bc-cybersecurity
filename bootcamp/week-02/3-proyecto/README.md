# 🔐 Proyecto: Acceso seguro para tu dominio

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-02-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

El sistema de tu dominio (el que te asignó el instructor) necesita un inicio de sesión. Construyes su núcleo: política de contraseñas, freno a los intentos y segundo factor. También justificas las decisiones según lo que protege **tu** sistema.

No hay interfaz ni base de datos. Es un módulo pequeño que puedas explicar línea por línea.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `auth_service.py` | Módulo con las funciones por completar |
| `test_auth.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `blocklist.txt` | Lista inicial de claves prohibidas |
| `decisiones.md` | Plantilla de tu justificación |

Copia la carpeta a tu repositorio. `hash_password` y `check_hash` ya están hechas; las estudiarás en la semana 04.

Para probar dentro del entorno, copia tu trabajo a `bootcamp/week-02/3-proyecto/mi-entrega/`, que Git ignora, o usa Python 3.12 o superior en tu equipo. Solo se necesita la biblioteca estándar.

```bash
python -m unittest -v
```

## Incremento 1: contraseña e intentos

1. **`password_problems`** devuelve la lista de problemas de una clave:
   - menos de 15 caracteres, o menos de 8 si la cuenta usa MFA;
   - está en la lista de bloqueo, sin importar mayúsculas;
   - contiene el nombre de usuario.

   No exijas símbolos ni mayúsculas.

2. **`Throttle`** frena los intentos por cuenta. Los primeros 3 fallos no esperan. Desde ahí, la espera es de 2, 4, 8… segundos, con máximo de 300. Un acceso correcto reinicia la cuenta.

3. **Adapta `blocklist.txt`**: agrega al menos 10 claves previsibles **en tu dominio**. Para una veterinaria: nombre del negocio, razas, el barrio con el año.

**Se entrega cuando** pasan las pruebas `TestPassword` y `TestThrottle`.

## Incremento 2: segundo factor e inicio completo

1. **`TotpVerifier.verify`** acepta el intervalo actual y los vecinos, y **rechaza un código ya usado**.
2. **`login`** une todo:
   - consulta el freno antes de comprobar la clave;
   - devuelve el **mismo** mensaje si falla el usuario, la clave o el código;
   - calcula un hash aunque el usuario no exista, para que el tiempo de respuesta no lo delate.
3. **`decisiones.md`**: completa la plantilla para tu dominio.
4. **Una prueba propia** en `test_auth.py`, sobre un caso que no esté cubierto.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué tu política no exige símbolos.
- Qué pasa si se quita la línea que recuerda el último código usado.
- Qué ataque queda sin cubrir. Siempre queda alguno.

En la sustentación se te pedirá un cambio pequeño, por ejemplo modificar la ventana o el máximo de espera, y predecir qué prueba falla.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `auth_service.py`, `test_auth.py`, `blocklist.txt` y `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] No hay contraseñas ni secretos reales
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-fuerza-y-filtraciones/README.md) · [Semana](../README.md)
