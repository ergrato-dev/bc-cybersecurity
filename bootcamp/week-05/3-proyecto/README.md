# 🧳 Proyecto: Copia de seguridad cifrada

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-05-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

El sistema de tu dominio exporta cada noche un archivo con datos sensibles y lo sube a una nube ajena. Construyes la herramienta que lo cifra antes de salir, permite cambiar la contraseña sin volver a cifrar todo y agrega un código de recuperación.

## Cómo funciona

El contenido se cifra una vez con una clave aleatoria, la **DEK**. Cada **ranura** guarda esa misma DEK cifrada con una contraseña distinta:

```text
contraseña → Argon2id → KEK → descifra la ranura → DEK → descifra los datos
```

Es el diseño de LUKS que viste en el ejercicio 03, en pequeño.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `vault.py` | Módulo por completar, con interfaz de línea de comandos lista |
| `test_vault.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Copia los archivos a `bootcamp/week-05/3-proyecto/mi-entrega/`, que Git ignora, y trabaja en el [entorno de prácticas](../../../labs/README.md):

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-05/3-proyecto/mi-entrega
python -m unittest -v
```

## Incremento 1: cifrar y descifrar

1. **`derive_kek`**: Argon2id con los parámetros recibidos y salida de 32 bytes.
2. **`make_slot`**: sal y nonce nuevos; cifra la DEK con la KEK. La etiqueta de la ranura va como dato asociado.
3. **`open_slot`**: el camino inverso.
4. **`seal`**: genera la DEK, cifra los datos con el **nombre** del archivo como dato asociado y crea la ranura `"principal"`.
5. **`unseal`**: obtiene la DEK con `find_dek`, que ya está hecha, y descifra.

**Se entrega cuando** pasa la clase `TestCifrado`.

## Incremento 2: cambiar la contraseña y recuperar

1. **`add_slot`**: con una contraseña válida, agrega otra ranura. Rechaza una etiqueta repetida.
2. **`remove_slot`**: retira una ranura. Rechaza retirar la última.
3. **Archivo de tu dominio**: crea `datos.csv` con al menos 10 filas **inventadas** y cífralo desde la línea de comandos.
4. **`decisiones.md`**: completa la plantilla.
5. **Una prueba propia** en `test_vault.py`.

**Se entrega cuando** pasan todas las pruebas y otra persona logra abrir tu copia con el código de recuperación.

```bash
python vault.py cifrar datos.csv datos.vault
python vault.py agregar datos.vault recuperacion
python vault.py descifrar datos.vault recuperado.csv
cmp datos.csv recuperado.csv && echo iguales
```

## Qué debes poder explicar

- Por qué cambiar la contraseña no toca los datos.
- Qué se detecta gracias a los datos asociados.
- Por qué retirar una ranura no deja fuera a quien ya copió la DEK.

En la sustentación se te pedirá alterar un campo del archivo y predecir en qué función falla.

## Límite conocido

La herramienta carga todo el archivo en memoria. Es adecuada para exportaciones pequeñas. Para archivos muy grandes se cifra por fragmentos, con un número de orden autenticado en cada uno.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `vault.py`, `test_vault.py`, `datos.vault` y `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] Los datos son inventados. Entregas también su contraseña de práctica, que no usas en ningún otro lugar
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-ecb-y-patrones/README.md) · [Semana](../README.md)
