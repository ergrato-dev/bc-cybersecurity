# 🏢 Proyecto: Una red para tu dominio

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-07-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

La organización de tu dominio tiene un solo servidor, un Wi-Fi para visitas y alguien que lo administra por SSH con contraseña. Defines quién puede llegar a qué, lo haces cumplir con un firewall y construyes una herramienta que revisa la configuración de SSH.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `politica.json` | Accesos permitidos por red |
| `probar.py` | Comprueba la política desde cada red. Está lista |
| `firewall.nft` | Reglas por escribir |
| `ssh_audit.py` | Auditor por completar |
| `sshd_config` | Configuración insegura por corregir |
| `test_ssh_audit.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Copia los archivos a `bootcamp/week-07/3-proyecto/mi-entrega/`, que Git ignora.

## Incremento 1: la política y el firewall

1. Asigna un uso de tu dominio a cada puerto en `decisiones.md`: por ejemplo, 8080 es el panel de inventario.
2. Ajusta `politica.json`. Mínimos obligatorios: la red de invitados llega a la web y a **nada más**; ningún puerto queda permitido sin motivo escrito.
3. Escribe `firewall.nft`: denegar por defecto, conexiones establecidas, tráfico local y **una regla por cada acceso** de tu política.

```bash
docker compose -f labs/red.compose.yaml up -d servidor
docker compose -f labs/red.compose.yaml exec servidor nft -f 3-proyecto/mi-entrega/firewall.nft
docker compose -f labs/red.compose.yaml run --rm oficina python 3-proyecto/mi-entrega/probar.py oficina
docker compose -f labs/red.compose.yaml run --rm invitado python 3-proyecto/mi-entrega/probar.py invitados
docker compose -f labs/red.compose.yaml down
```

**Se entrega cuando** `probar.py` termina en «Cumple la política» desde ambas redes.

## Incremento 2: el auditor de SSH

Desde el [entorno de prácticas](../../../labs/README.md):

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-07/3-proyecto/mi-entrega
python -m unittest -v
python ssh_audit.py sshd_config
```

1. **`parse`**: convierte la salida de `sshd -T` en un diccionario de listas.
2. **`audit`**: devuelve los hallazgos según `EXPECTED`, los límites y los algoritmos débiles.
3. **`sshd_config`**: corrígelo hasta que el auditor no encuentre nada.
4. **Una comprobación propia** en `audit`, con su prueba.

**Se entrega cuando** pasan todas las pruebas y el auditor termina sin hallazgos en tu archivo.

## Qué debes poder explicar

- Por qué la política se escribe antes que las reglas.
- Por qué el auditor lee `sshd -T` y no el archivo.
- Qué ataque sigue siendo posible aunque el firewall cumpla la política.

En la sustentación se te pedirá cambiar un acceso y predecir el resultado de `probar.py`.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] Los siete archivos, con tus cambios
- [ ] La salida de `probar.py` desde las dos redes, pegada en `decisiones.md`
- [ ] No hay direcciones, claves ni nombres de redes reales
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-wpa2/README.md) · [Semana](../README.md)
