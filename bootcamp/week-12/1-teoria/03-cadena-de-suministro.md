# 🔗 Cadena de suministro

## 🎯 Objetivos

- Reconocer cómo llega código ajeno a tu programa.
- Explicar las formas de ataque más frecuentes.
- Aplicar cinco defensas concretas.

## 1. Código que no escribiste

Instalas un paquete y llegan veinte. Los que pediste son dependencias **directas**; los que ellas necesitan, **transitivas**. Todos corren con los permisos de tu programa, y muchos los mantiene una sola persona en su tiempo libre.

![Lo que hay detrás de una instalación](../0-assets/03-cadena.svg)

La cadena incluye también las imágenes de contenedor, las acciones de CI, los complementos del editor y el equipo donde compilas.

## 2. Cómo se ataca

| Ataque | Cómo funciona |
| --- | --- |
| **Nombre parecido** (*typosquatting*) | `reqeusts` en lugar de `requests` |
| **Nombre inventado por IA** (*slopsquatting*) | Un asistente recomienda un paquete que no existe y alguien lo registra |
| **Confusión de dependencias** | Un paquete público con el nombre de uno interno y versión mayor |
| **Cuenta robada** | Se publica una versión maliciosa de un paquete legítimo |
| **Mantenedor infiltrado** | Alguien gana confianza durante meses, como en `xz` (semana 07) |
| **Proceso de construcción** | El código es bueno y el binario publicado no |

### Caso: SolarWinds, 2020

Los atacantes entraron al sistema de **compilación** de un programa de administración de redes. El código fuente se veía limpio, y la actualización salió firmada con el certificado legítimo. La instalaron unas 18.000 organizaciones. La firma demostraba quién lo publicó, no que fuera inofensivo.

### Caso: el gusano de npm, 2025

En septiembre, un programa malicioso llamado Shai-Hulud se propagó solo por el registro de npm. Al instalar un paquete afectado, buscaba credenciales en el equipo; si encontraba las de npm, publicaba versiones infectadas de los paquetes de **esa** persona. Alcanzó a cientos de paquetes en pocos días.

La mayoría de estas versiones se detecta y retira en horas o días. Ese dato sostiene una de las mejores defensas.

## 3. Cinco defensas

**1. Menos dependencias.** ¿Necesitas un paquete para diez líneas? Antes de agregarlo, revisa nombre exacto, repositorio, actividad y quién lo mantiene.

**2. Versiones fijas y archivo de bloqueo.** `uv.lock` o `pnpm-lock.yaml` guarda la versión exacta de **todo**, incluidas las transitivas, con su hash (semana 04). Si alguien cambia el archivo en el servidor, la instalación falla. Va en Git, y en producción se instala sin modificarlo:

```bash
uv sync --locked
```

**3. Esperar.** No instales versiones con menos de siete días, salvo un arreglo urgente. Dejas que otros descubran el problema:

```toml
[tool.uv]
exclude-newer = "7 days"
```

**4. Sin scripts de instalación por defecto.** Muchos ataques se ejecutan **al instalar**, antes de que uses el paquete. pnpm los bloquea salvo autorización.

**5. Permisos mínimos en CI.** El proceso de construcción tiene las llaves de todo. Fija las acciones por el hash del commit, no por etiqueta: en marzo de 2025 alguien movió las etiquetas de `tj-actions/changed-files` a código que exponía secretos, y la usaban más de 23.000 repositorios.

La espera y la urgencia chocan: un arreglo de una falla en KEV no espera siete días. Es una excepción que se decide y se anota.

## 4. Procedencia

La firma dice **quién**. La **procedencia** dice **cómo**: de qué repositorio, qué commit y qué proceso salió un archivo. **SLSA** define niveles, y **Sigstore** permite firmar sin guardar una clave de larga duración. PyPI y npm ya muestran esta información en muchos paquetes.

## ✅ Comprueba que lo entendiste

1. ¿Por qué la firma de SolarWinds no protegió a sus clientes?
2. ¿De qué protege el hash del archivo de bloqueo y de qué no?
3. Un asistente de IA te propone un paquete que no conoces. ¿Qué revisas?

[← Priorizar](02-priorizar.md) · [Siguiente: SBOM →](04-sbom.md)
