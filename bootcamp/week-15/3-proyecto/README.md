# 🛰️ Proyecto: Desplegar un asistente sin regalar el servidor

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-15-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio va a publicar un asistente que consulta registros y envía mensajes. Quien lo preparó dejó una configuración de Docker insegura y le dio al modelo acceso directo a todo. Auditas y corriges el despliegue, y construyes la **compuerta** que decide qué puede hacer el modelo.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `compose.yaml` | Despliegue inseguro, a propósito. **No lo levantes** |
| `compose.json` | El mismo despliegue, en el formato que lee tu auditor |
| `auditar.py` | Auditor por completar |
| `compuerta.py` | Compuerta de herramientas por completar |
| `test_despliegue.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

> Pistas para `db`: en la imagen Alpine, `postgres` es el usuario 70. Con el disco de solo lectura necesita `tmpfs` en `/tmp` y en `/var/run/postgresql`, este último con `uid=70,gid=70`.

Copia la carpeta a `bootcamp/week-15/3-proyecto/mi-entrega/`, que Git ignora. Las pruebas corren en el laboratorio:

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-15/3-proyecto/mi-entrega
python -m unittest -v
```

Cada vez que cambies `compose.yaml`, regenera el JSON **en tu terminal**, dentro de tu carpeta:

```bash
docker compose config --no-path-resolution --format json > compose.json
```

## Incremento 1: el despliegue

1. **`auditar.py`**: completa las nueve comprobaciones que faltan de `audit_service`.
2. **`compose.yaml`**: corrígelo hasta que tu auditor no encuentre nada. El servicio `panel` controla todo el servidor: decide si hace falta.
3. **La clave**: pásala como secreto de Compose desde un archivo. PostgreSQL la lee con `POSTGRES_PASSWORD_FILE`. El archivo `clave_base.txt` ya está en `.gitignore`; créalo así:

   ```bash
   openssl rand -hex 16 > clave_base.txt && chmod 644 clave_base.txt
   ```

   Compose lo monta con los permisos que tiene en tu equipo, y `postgres` corre con otro usuario. Por eso necesita lectura.
4. **Compruébalo de verdad**: que no haya hallazgos no significa que funcione. `docker compose up -d --wait` debe terminar sin error; después, `docker compose down --volumes`.

**Se entrega cuando** pasan `TestAuditor` y `TestDespliegue`, y el servicio arranca.

## Incremento 2: la compuerta

El modelo **pide** usar una herramienta; `compuerta.py` **decide**:

1. Solo herramientas conocidas y permitidas para el rol de la **persona**.
2. Solo los argumentos esperados, con su tipo.
3. Solo registros que esa persona puede ver.
4. Destinatarios de una lista cerrada, y confirmación con los datos reales.
5. Máximo de peticiones por conversación, contando las rechazadas.
6. Salida escapada y sin claves.

Además: **`decisiones.md`** y **una prueba propia** con un abuso de tu dominio.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Qué estorba a un atacante cada línea que agregaste a `compose.yaml`.
- Por qué la compuerta no lee las instrucciones del modelo ni confía en ellas.
- Qué ataque seguiría siendo posible.

En la sustentación se te pedirá agregar una herramienta nueva, con su rol, sus argumentos y su prueba.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `compose.json` regenerado
- [ ] Todas las pruebas pasan
- [ ] Ninguna clave en los archivos
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-contenedores/README.md) · [Semana](../README.md)
