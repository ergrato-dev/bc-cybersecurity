# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir al **Bootcamp de Ciberseguridad**! Este documento proporciona las pautas para contribuir al proyecto.

## 📋 Tabla de Contenidos

- [Código de Conducta](#-código-de-conducta)
- [¿Cómo Puedo Contribuir?](#-cómo-puedo-contribuir)
- [Configuración del Entorno](#-configuración-del-entorno)
- [Estilo de Código](#-estilo-de-código)
- [Commits y Pull Requests](#-commits-y-pull-requests)
- [Estructura del Proyecto](#-estructura-del-proyecto)

---

## 📜 Código de Conducta

Este proyecto adhiere al [Código de Conducta](CODE_OF_CONDUCT.md). Al participar, se espera que respetes este código. Por favor, reporta comportamientos inaceptables a los mantenedores del proyecto.

### ⚠️ Consideraciones Éticas de Seguridad

Como bootcamp de ciberseguridad, tenemos responsabilidades adicionales:

- **Solo contenido ético**: Todo material debe enfocarse en defensa y hacking ético
- **Disclosure responsable**: No publicar exploits 0-day o vulnerabilidades activas
- **Contexto educativo**: Siempre incluir advertencias sobre uso ético
- **Entornos seguros**: Labs deben ejecutarse en entornos aislados

---

## 🎯 ¿Cómo Puedo Contribuir?

### 🐛 Reportar Bugs

Si encuentras un bug, por favor abre un [Issue](https://github.com/epti-dev/bc-cybersecurity/issues/new?template=bug_report.md) con:

- Descripción clara del problema
- Pasos para reproducirlo
- Comportamiento esperado vs actual
- Screenshots si aplica
- Información del entorno (OS, versiones)

### 💡 Sugerir Mejoras

Para sugerir nuevas funcionalidades o mejoras:

1. Revisa los [Issues existentes](https://github.com/epti-dev/bc-cybersecurity/issues) para evitar duplicados
2. Abre un nuevo Issue con la etiqueta `enhancement`
3. Describe claramente la mejora propuesta
4. Explica el caso de uso y beneficios

### 📚 Contribuir Contenido

Áreas donde puedes contribuir:

| Área                     | Descripción                              |
| ------------------------ | ---------------------------------------- |
| ✨ **Ejercicios**        | Labs de seguridad y ejercicios prácticos |
| 📖 **Teoría**            | Mejoras en explicaciones de conceptos    |
| 🎨 **Recursos visuales** | Diagramas SVG de ataques/defensas        |
| 🐛 **Correcciones**      | Errores en código o texto                |
| 🌐 **Traducciones**      | Contenido en otros idiomas               |
| 📹 **Videos**            | Tutoriales complementarios               |
| 🔬 **Labs**              | Nuevos entornos Docker vulnerables       |
| 🛡️ **CTF**               | Desafíos Capture The Flag                |

### 🔧 Contribuir Código

1. Fork del repositorio
2. Crea una rama para tu feature
3. Implementa los cambios
4. Escribe/actualiza documentación si aplica
5. Asegura que los labs funcionan
6. Envía un Pull Request

---

## ⚙️ Configuración del Entorno

### Prerrequisitos

- Docker y Docker Compose
- Git
- VS Code (recomendado)
- Linux/WSL2 (recomendado para labs)

### Pasos

```bash
# 1. Fork y clonar
git clone https://github.com/TU-USUARIO/bc-cybersecurity.git
cd bc-cybersecurity

# 2. Agregar upstream
git remote add upstream https://github.com/epti-dev/bc-cybersecurity.git

# 3. Crear rama de trabajo
git checkout -b feature/mi-contribucion

# 4. Abrir en VS Code
code .
```

### Sincronizar con Upstream

```bash
git fetch upstream
git checkout main
git merge upstream/main
```

### Verificar Labs Docker

> La carpeta `labs/` está planificada y aún no existe. Estos pasos aplican cuando se agregue.

```bash
# Asegurar que los labs funcionan
cd labs/
docker compose up -d

# Verificar que los servicios están corriendo
docker compose ps

# Limpiar después de probar
docker compose down -v
```

---

## 🎨 Estilo de Código

### Bash/Shell Scripts

- **Shebang**: `#!/bin/bash` o `#!/usr/bin/env bash`
- **Comentarios**: En español para explicaciones
- **Variables**: `UPPER_CASE` para constantes, `snake_case` para variables
- **Manejo de errores**: Usar `set -e` y trap

```bash
#!/bin/bash
# Escaneo de puertos básico
# Uso: ./scan.sh <target>

set -e

TARGET="${1:?Error: Especifica un target}"
OUTPUT_DIR="./results"

# Crear directorio de resultados
mkdir -p "$OUTPUT_DIR"

# Ejecutar escaneo
nmap -sV -sC -oN "$OUTPUT_DIR/scan.txt" "$TARGET"
```

### Python (para scripts)

- **Versión**: Python 3.11+
- **Type hints**: Obligatorios
- **Formateo**: Seguir PEP 8
- **Nomenclatura**:
  - Variables/funciones: `snake_case`
  - Clases: `PascalCase`
  - Constantes: `UPPER_SNAKE_CASE`

```python
#!/usr/bin/env python3
"""
Script de ejemplo: Generador de hashes seguros
Semana 04 - Hashing
"""
import hashlib
import secrets
from typing import Optional


def generate_secure_hash(
    password: str,
    salt: Optional[bytes] = None
) -> tuple[str, bytes]:
    """
    Genera un hash seguro con salt aleatorio.

    Args:
        password: Contraseña a hashear
        salt: Salt opcional (se genera si no se proporciona)

    Returns:
        Tupla con (hash_hex, salt)
    """
    if salt is None:
        salt = secrets.token_bytes(32)

    hash_bytes = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        iterations=100_000
    )
    return hash_bytes.hex(), salt
```

### Markdown

- Usar encabezados jerárquicos (`#`, `##`, `###`)
- Incluir emojis para mejorar legibilidad (con moderación)
- Código con syntax highlighting
- Enlaces relativos para archivos internos
- **Advertencias de seguridad** donde aplique

```markdown
## ⚠️ Advertencia de Seguridad

> **IMPORTANTE**: Este ejercicio debe realizarse SOLO en entornos
> controlados. Nunca ejecutes estos comandos en sistemas sin autorización.
```

### Recursos Visuales

- **Formato**: SVG preferido
- **Tema**: Dark mode
- **Sin degradados**: Solo colores sólidos
- **Paleta**: Verde terminal (#00FF00), Azul (#0066CC), Rojo alerta (#FF0000)

---

## 📝 Commits y Pull Requests

### Conventional Commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/). Formato:

```
<tipo>[alcance opcional]: <descripción>

[cuerpo opcional]

[footer opcional]
```

#### Tipos de Commit

| Tipo       | Descripción                            |
| ---------- | -------------------------------------- |
| `feat`     | Nueva funcionalidad                    |
| `fix`      | Corrección de bug                      |
| `docs`     | Cambios en documentación               |
| `style`    | Formateo, sin cambios de código        |
| `refactor` | Refactorización de código              |
| `test`     | Agregar o modificar tests              |
| `chore`    | Tareas de mantenimiento                |
| `security` | Cambios relacionados con seguridad     |
| `lab`      | Cambios en labs o ejercicios prácticos |

#### Guía: What? For? Impact?

Al escribir un mensaje de commit, responde estas tres preguntas:

1. **What?** - ¿Qué cambió? (descripción concisa)
2. **For?** - ¿Por qué se hizo este cambio? (contexto/motivación)
3. **Impact?** - ¿Qué impacto tiene? (efectos secundarios, breaking changes)

#### Ejemplos

```bash
# Nueva funcionalidad
git commit -m "feat(week-02): add password cracking lab with hashcat

Add hands-on exercise covering:
- Dictionary attacks
- Brute force attacks
- Rainbow tables defense

This enables students to understand password security weaknesses."

# Corrección
git commit -m "fix(week-05): correct AES key size in encryption example

The example used 128-bit key but documentation stated 256-bit.
Now both match and follow best practices.

Closes #15"

# Seguridad
git commit -m "security(week-08): update TLS configuration examples

BREAKING CHANGE: Removed TLS 1.0 and 1.1 examples.
Only TLS 1.2+ configurations are now shown."

# Documentación
git commit -m "docs(week-04): add cryptography theory diagrams"

# Lab
git commit -m "lab(week-09): add SQL injection practice environment

Includes:
- DVWA configuration
- Custom vulnerable app
- Step-by-step guide"
```

### Pull Requests

1. **Título**: Descriptivo y conciso
2. **Descripción**: Usa la plantilla proporcionada
3. **Referencias**: Vincula Issues relacionados (`Fixes #123`)
4. **Pruebas**: Asegura que los labs funcionan en Docker
5. **Revisión**: Espera feedback antes de merge

---

## 📁 Estructura del Proyecto

```
bc-cybersecurity/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── lab_request.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── copilot-instructions.md
├── _assets/                  # Assets globales
├── _docs/                    # Documentación general
├── _scripts/                 # Scripts de utilidad
├── bootcamp/
│   └── week-XX/
│       ├── README.md
│       ├── rubrica-evaluacion.md
│       ├── 0-assets/
│       ├── 1-teoria/
│       ├── 2-ejercicios/
│       ├── 3-proyecto/
│       ├── 4-recursos/
│       └── 5-glosario/
├── labs/                     # Planificada, aún no existe
│   ├── docker-compose.yml
│   └── vulnerable-apps/
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── README.md
├── README-EN.md
├── SECURITY.md
└── CHANGELOG.md
```

### Convenciones de Archivos

- **Nombres**: `snake_case` para scripts, `kebab-case` para markdown
- **Carpetas de semanas**: `week-01`, `week-02`, etc.
- **Assets**: Nombres descriptivos (`sql-injection-flow.svg`)
- **Labs**: Configuración Docker aislada

---

## ✅ Checklist antes de enviar PR

- [ ] El código sigue las guías de estilo
- [ ] Los commits siguen Conventional Commits
- [ ] La documentación está actualizada
- [ ] Los ejemplos de código funcionan
- [ ] No hay errores de sintaxis o typos
- [ ] Los assets SVG usan tema dark
- [ ] Los labs Docker funcionan correctamente
- [ ] Se incluyen advertencias éticas donde aplique
- [ ] No se exponen vulnerabilidades reales 0-day

---

## 🙏 Reconocimiento

Todos los contribuidores serán reconocidos en el README principal y en la sección de agradecimientos.

---

## ❓ ¿Preguntas?

- 💬 [GitHub Discussions](https://github.com/epti-dev/bc-cybersecurity/discussions)
- 🐛 [GitHub Issues](https://github.com/epti-dev/bc-cybersecurity/issues)

¡Gracias por contribuir! 🎉

> **Recuerda**: Contribuye de manera ética. La ciberseguridad se trata de proteger, no de dañar.
