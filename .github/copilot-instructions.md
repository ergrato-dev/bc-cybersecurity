# 🤖 Instrucciones para GitHub Copilot

## 📋 Contexto del Bootcamp

Este es un **Bootcamp de Cybersecurity** estructurado para llevar a estudiantes desde los fundamentos hasta un nivel intermedio en seguridad informática, basado en el contenido de **CS50 Cybersecurity de Harvard**.

### 📊 Datos del Bootcamp

- **Duración**: 16 semanas
- **Dedicación semanal**: 10 horas
- **Total de horas**: 160 horas
- **Nivel de salida**: Analista de Seguridad Junior / Usuario Avanzado en Ciberseguridad
- **Enfoque**: Seguridad práctica y conceptual
- **Stack**: Linux, herramientas de seguridad, Python para scripting básico

---

## 🎯 Objetivos de Aprendizaje

Al finalizar el bootcamp, los estudiantes serán capaces de:

- ✅ Comprender la triada CIA (Confidencialidad, Integridad, Disponibilidad)
- ✅ Asegurar cuentas con autenticación robusta y MFA
- ✅ Entender criptografía simétrica y asimétrica
- ✅ Identificar y mitigar vulnerabilidades comunes (OWASP Top 10)
- ✅ Configurar redes seguras (Wi-Fi, VPN, firewalls)
- ✅ Reconocer y prevenir ataques de ingeniería social y phishing
- ✅ Proteger la privacidad personal y corporativa
- ✅ Realizar análisis básico de seguridad y pentesting ético
- ✅ Responder a incidentes de seguridad
- ✅ Participar en CTF (Capture The Flag) básicos

---

## 📚 Estructura del Bootcamp

### Distribución por Etapas

#### **Fundamentos (Semanas 1-3)** - 30 horas

- **01 Introducción y fundamentos**: Triada CIA, threat modeling, análisis de riesgos
- **02 Seguridad de cuentas**: Contraseñas, gestores de contraseñas, 2FA/MFA, passkeys
- **03 Phishing e ingeniería social**: Phishing, pretexting, fraude con IA, reporte de incidentes

#### **Criptografía (Semanas 4-6)** - 30 horas

- **04 Hashing**: Funciones hash criptográficas, sal, rainbow tables, almacenamiento de contraseñas
- **05 Cifrado simétrico**: AES, modos autenticados, cifrado de disco, datos en reposo
- **06 Cifrado asimétrico y PKI**: RSA, Diffie-Hellman, firmas digitales, certificados

#### **Redes (Semanas 7-8)** - 20 horas

- **07 Redes seguras**: Wi-Fi (WPA2/WPA3), VPN, SSH, firewalls, DNS seguro
- **08 HTTPS/TLS y transición poscuántica**: TLS, datos en tránsito, ML-KEM y ML-DSA (FIPS 203 y 204)

#### **Software (Semanas 9-10)** - 20 horas

- **09 Seguridad de software I**: SQL injection, XSS, CSRF: detección y mitigación
- **10 Seguridad de software II**: OWASP Top 10:2025, control de acceso, APIs

#### **Sistemas y vulnerabilidades (Semanas 11-12)** - 20 horas

- **11 Seguridad de sistemas**: Malware, DDoS, buffer overflow, reverse engineering básico, hardening
- **12 Vulnerabilidades y cadena de suministro**: CVE/CVSS, priorización, dependencias, SBOM

#### **Privacidad y respuesta (Semanas 13-14)** - 20 horas

- **13 Privacidad**: Tracking, cookies, fingerprinting, Tor, Ley 1581 de 2012 (Colombia)
- **14 Detección y respuesta a incidentes**: Registros, alertas, contención, recuperación, lecciones aprendidas

#### **Entornos modernos (Semana 15)** - 10 horas

- **15 Contenedores, nube y LLM**: Aislamiento, permisos, secretos, OWASP Top 10 for LLM Applications 2025

#### **Proyecto final y CTF (Semana 16)** - 10 horas

- **16 Proyecto final y CTF**: Proyecto integrador, pentesting básico, Capture The Flag, sustentación

---

## 🗂️ Estructura de Carpetas

Cada semana sigue esta estructura estándar:

```
bootcamp/week-XX/
├── README.md                 # Descripción y objetivos de la semana
├── rubrica-evaluacion.md     # Criterios de evaluación detallados
├── 0-assets/                 # Imágenes, diagramas y recursos visuales
├── 1-teoria/                 # Material teórico (archivos .md)
├── 2-ejercicios/             # Ejercicios guiados paso a paso
├── 3-proyecto/               # Proyecto semanal integrador
│   ├── README.md             # Instrucciones del proyecto
│   └── starter/              # Código/archivos iniciales para el estudiante
├── 4-recursos/               # Recursos adicionales
│   ├── ebooks-free/          # Libros electrónicos gratuitos
│   ├── videografia/          # Videos y tutoriales recomendados
│   └── webgrafia/            # Enlaces y documentación
└── 5-glosario/               # Términos clave de la semana (A-Z)
    └── README.md
```

### 📁 Carpetas Raíz

- **`_assets/`**: Recursos visuales globales (logos, headers, etc.)
- **`_docs/`**: Documentación general que aplica a todo el bootcamp
- **`_scripts/`**: Scripts de automatización y utilidades
- **`bootcamp/`**: Contenido semanal del bootcamp

---

## 🎓 Componentes de Cada Semana

### 1. **Teoría** (1-teoria/)

- Archivos markdown con explicaciones conceptuales
- Ejemplos prácticos con comandos y herramientas
- Diagramas y visualizaciones de ataques/defensas
- Referencias a documentación oficial y estándares (NIST, OWASP)

### 2. **Ejercicios** (2-ejercicios/)

- Ejercicios guiados paso a paso
- Incremento progresivo de dificultad
- Labs prácticos con máquinas virtuales cuando aplique
- Casos de uso del mundo real

#### 📋 Formato de Ejercicios

Los ejercicios son **tutoriales guiados**, NO tareas con TODOs. El estudiante aprende siguiendo pasos:

**README.md del ejercicio:**

```markdown
### Paso 1: Analizar una contraseña débil

Explicación del concepto con ejemplo:

\`\`\`bash

# Usando hashcat para demostrar debilidad de contraseñas

hashcat -m 0 -a 0 hash.txt wordlist.txt
\`\`\`

**Abre la terminal** y ejecuta los comandos paso a paso.
```

> ⚠️ **IMPORTANTE**: Los ejercicios NO tienen carpeta `solution/`. El estudiante aprende ejecutando comandos y verificando resultados.

### 3. **Proyecto** (3-proyecto/)

- Proyecto integrador que consolida lo aprendido
- README.md con instrucciones claras
- Archivos iniciales en `starter/`
- Sin carpeta `solution/`: este repositorio no lleva soluciones
- Criterios de evaluación específicos

### 4. **Recursos** (4-recursos/)

- **ebooks-free/**: Libros gratuitos relevantes (OWASP guides, NIST, etc.)
- **videografia/**: Videos tutoriales complementarios
- **webgrafia/**: Enlaces a documentación y artículos

### 5. **Glosario** (5-glosario/)

- Términos técnicos ordenados alfabéticamente
- Definiciones claras y concisas
- Ejemplos cuando aplique

---

## 📝 Convenciones de Código y Comandos

### Estilo para Scripts y Comandos

```bash
# ✅ BIEN - Comentarios claros en español
# Escaneo de puertos con nmap
nmap -sV -sC -p- target.com

# ✅ BIEN - Scripts Python con type hints
def hash_password(password: str) -> str:
    """Genera hash seguro de contraseña."""
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()

# ❌ MAL - Sin comentarios ni contexto
nmap target.com
```

### Nomenclatura

- **Variables y funciones**: snake_case
- **Constantes**: UPPER_SNAKE_CASE
- **Clases**: PascalCase
- **Archivos**: snake_case.py o kebab-case.md
- **Idioma**: Inglés para código, español para documentación

### Herramientas Principales del Bootcamp

| Herramienta        | Uso                         |
| ------------------ | --------------------------- |
| `nmap`             | Escaneo de redes y puertos  |
| `hashcat` / `john` | Cracking de hashes          |
| `wireshark`        | Análisis de tráfico de red  |
| `burpsuite`        | Testing de aplicaciones web |
| `metasploit`       | Framework de pentesting     |
| `openssl`          | Criptografía y certificados |
| `gpg`              | Cifrado y firmas            |
| `ssh`              | Conexiones seguras          |

---

## 🧪 Labs y Entornos de Práctica

### Entornos Recomendados

> La carpeta `labs/` está planificada y aún no existe. No la enlaces ni la menciones en los pasos para aprendices hasta crearla.

```
labs/
├── docker-compose.yml        # Orquestación de servicios vulnerables
├── vulnerable-apps/          # Aplicaciones vulnerables para práctica
│   ├── dvwa/                 # Damn Vulnerable Web App
│   ├── juice-shop/           # OWASP Juice Shop
│   └── metasploitable/       # VM vulnerable
└── scripts/
    ├── setup.sh              # Configuración inicial
    └── teardown.sh           # Limpieza
```

### Docker para Labs Seguros

```bash
# Levantar entorno de práctica aislado
docker compose up -d

# Acceder a aplicación vulnerable
docker compose exec dvwa bash

# Detener y limpiar
docker compose down -v
```

---

## 📖 Documentación

### README.md de Semana

Debe incluir:

1. **Título y descripción**
2. **🎯 Objetivos de aprendizaje**
3. **📚 Requisitos previos**
4. **🗂️ Estructura de la semana**
5. **📝 Contenidos** (con enlaces a teoría/ejercicios)
6. **⏱️ Distribución del tiempo** (10 horas)
7. **📌 Entregables**
8. **🔗 Navegación** (anterior/siguiente semana)

### Archivos de Teoría

```markdown
# Título del Tema

## 🎯 Objetivos

- Objetivo 1
- Objetivo 2

## 📋 Contenido

### 1. Introducción

### 2. Conceptos Clave

### 3. Demostración Práctica

### 4. Mitigaciones y Defensas

## 📚 Recursos Adicionales

## ✅ Checklist de Verificación
```

---

## 🎨 Recursos Visuales y Estándares de Diseño

### Formato de Assets

- ✅ **Preferir SVG** para todos los diagramas, iconos y gráficos
- ❌ **NO usar ASCII art** para diagramas o visualizaciones
- ✅ Usar PNG/JPG solo para screenshots de herramientas
- ✅ Optimizar imágenes antes de incluirlas

### Criterio para Assets SVG por Semana

Los assets SVG en `0-assets/` de cada semana tienen un propósito educativo específico:

- ✅ **Diagramas de ataques** (flujo de SQL injection, XSS, etc.)
- ✅ **Arquitectura de seguridad** (firewalls, DMZ, capas)
- ✅ **Visualización de protocolos** (handshake TLS, Diffie-Hellman)
- ✅ **Headers de semana** para identificación visual

### Nomenclatura de Assets

```
0-assets/
├── 01-nombre-descriptivo.svg
├── 02-otro-concepto.svg
├── 03-diagrama-ataque.svg
└── week-XX-header.svg
```

### Tema Visual

- 🌙 **Tema dark** para todos los assets visuales
- ❌ **Sin degradés** (gradients) en diseños
- ✅ Colores sólidos con paleta de ciberseguridad (verde terminal #00FF00, azul #0066CC, rojo alerta #FF0000)
- ✅ Mantener consistencia visual entre semanas

---

## 🌐 Idioma y Nomenclatura

### Código y Comandos Técnicos

- ✅ **Nomenclatura en inglés** (variables, funciones, scripts)
- ✅ **Comentarios de código en español** (para explicar conceptos)
- ✅ Usar términos técnicos estándar de la industria

```bash
# ✅ CORRECTO - Comando en inglés, comentario explicativo en español
# Escaneo de servicios: detecta versiones y ejecuta scripts por defecto
nmap -sV -sC 192.168.1.1
```

### Documentación

- ✅ **Documentación en español** (READMEs, teoría, guías)
- ✅ Explicaciones y tutoriales en español
- ✅ Términos técnicos en inglés cuando sea estándar (phishing, malware, firewall)

---

## 🔐 Mejores Prácticas de Seguridad

### Ética y Legalidad

- ⚠️ **SIEMPRE** obtener autorización antes de hacer pruebas de seguridad
- ⚠️ **NUNCA** atacar sistemas sin permiso explícito
- ✅ Usar entornos controlados (VMs, Docker, labs)
- ✅ Documentar todas las actividades de testing
- ✅ Reportar vulnerabilidades de manera responsable

### Principios de Defensa

- **Defense in Depth**: Múltiples capas de seguridad
- **Least Privilege**: Mínimos permisos necesarios
- **Zero Trust**: No confiar, siempre verificar
- **Security by Design**: Seguridad desde el diseño

### Código Seguro

- Validar TODOS los inputs del usuario
- No hardcodear contraseñas o secrets
- Usar variables de entorno para configuración sensible
- Sanitizar datos antes de operaciones
- Usar hashing seguro para contraseñas (bcrypt/argon2)

---

## 📊 Evaluación

Cada semana incluye **tres tipos de evidencias**:

1. **Conocimiento 🧠** (30%): Evaluaciones teóricas, cuestionarios
2. **Desempeño 💪** (40%): Labs prácticos y ejercicios
3. **Producto 📦** (30%): Proyecto entregable funcional

### Criterios de Aprobación

- Mínimo **70%** en cada tipo de evidencia
- Entrega puntual de proyectos
- Labs completados correctamente
- Documentación de hallazgos (cuando aplique)

---

## 🔄 Control de Versiones y Commits

### Conventional Commits

Todos los mensajes de commit deben seguir el estándar **Conventional Commits** en **inglés**.

#### Formato

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

#### Tipos Permitidos

| Tipo       | Descripción                                           |
| ---------- | ----------------------------------------------------- |
| `feat`     | Nueva funcionalidad                                   |
| `fix`      | Corrección de bug                                     |
| `docs`     | Cambios en documentación                              |
| `style`    | Formato, espacios, puntuación (sin cambios de código) |
| `refactor` | Refactorización de código                             |
| `test`     | Agregar o modificar tests                             |
| `chore`    | Tareas de mantenimiento, configuración                |
| `security` | Cambios relacionados con seguridad                    |
| `lab`      | Cambios en labs o ejercicios prácticos                |

#### Guía: What? For? Impact?

Al escribir un mensaje de commit, responde estas tres preguntas:

1. **What?** - ¿Qué cambió? (descripción concisa)
2. **For?** - ¿Por qué se hizo este cambio? (contexto/motivación)
3. **Impact?** - ¿Qué impacto tiene? (efectos secundarios, breaking changes)

#### Ejemplos

```bash
# ✅ CORRECTO - Claro, descriptivo, en inglés
feat(week-02): add password cracking lab with hashcat

Add hands-on exercise covering:
- Dictionary attacks
- Brute force attacks
- Rainbow tables defense

This enables students to understand password security weaknesses.

# ✅ CORRECTO - Fix con contexto
fix(week-05): correct AES key size in encryption example

The example used 128-bit key but documentation stated 256-bit.
Now both match and follow best practices.

Closes #15

# ✅ CORRECTO - Security con impacto
security(week-08): update TLS configuration examples

BREAKING CHANGE: Removed TLS 1.0 and 1.1 examples.
Only TLS 1.2+ configurations are now shown.

# ✅ CORRECTO - Docs simple
docs(week-04): add cryptography theory diagrams

# ❌ INCORRECTO - Vago, sin contexto
fix: bug

# ❌ INCORRECTO - En español
feat: agregar contenido de la semana 2

# ❌ INCORRECTO - Demasiado largo en una línea
feat(week-01): add all theory files for CIA triad and threat modeling and authentication
```

#### Scope Sugeridos

- `week-XX` - Contenido de semana específica
- `docs` - Documentación general
- `assets` - Recursos visuales
- `labs` - Entornos de práctica
- `config` - Configuración del proyecto

---

## 🚀 Metodología de Aprendizaje

### Estrategias Didácticas

- **Aprendizaje Basado en Problemas**: Escenarios reales de seguridad
- **Labs Hands-On**: Práctica en entornos controlados
- **CTF (Capture The Flag)**: Desafíos gamificados
- **Case Studies**: Análisis de brechas de seguridad reales
- **Red Team vs Blue Team**: Ejercicios de ataque y defensa

### Distribución del Tiempo (10h/semana)

- **Teoría**: 3 horas
- **Labs/Ejercicios**: 3.5 horas
- **Proyecto**: 3.5 horas

---

## 🤖 Instrucciones para Copilot

Cuando trabajes en este proyecto:

### Límites de Respuesta

1. **Divide respuestas largas**

   - ❌ **NUNCA generar respuestas que superen los límites de tokens**
   - ✅ **SIEMPRE dividir contenido extenso en múltiples entregas**
   - ✅ Crear contenido por secciones, esperar confirmación del usuario
   - ✅ Priorizar calidad sobre cantidad en cada entrega

2. **Estrategia de División**
   - Para semanas completas: dividir por carpetas (teoria → ejercicios → proyecto)
   - Para archivos grandes: dividir por secciones lógicas
   - Siempre indicar claramente qué parte se entrega y qué falta

### Generación de Contenido

1. **Enfoque práctico y seguro**

   - Siempre incluir advertencias de ética y legalidad
   - Proporcionar entornos seguros para práctica (Docker, VMs)
   - Explicar tanto el ataque como la defensa
   - Usar ejemplos del mundo real (con referencias)

2. **Comandos y herramientas**

   - Explicar cada flag y parámetro usado
   - Mostrar output esperado cuando sea relevante
   - Incluir alternativas cuando existan
   - Documentar requisitos previos

3. **Código Python para scripting**

   - Usar Python 3.11+ con type hints
   - Comentarios educativos en español
   - Scripts funcionales y seguros
   - Incluir manejo de errores

```python
#!/usr/bin/env python3
"""
Script de ejemplo: Generador de hashes seguros
Semana 04 - Hashing
"""
import hashlib
import secrets

def generate_secure_hash(password: str, salt: bytes | None = None) -> tuple[str, bytes]:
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

    # Usar PBKDF2 con SHA-256 y 100,000 iteraciones
    hash_bytes = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        iterations=100_000
    )
    return hash_bytes.hex(), salt
```

### Creación de Contenido

1. **Estructura clara y progresiva**

   - De lo simple a lo complejo
   - Conceptos construidos sobre conocimientos previos
   - Ejemplos antes de teoría abstracta

2. **Casos de estudio reales**

   - Brechas de seguridad documentadas
   - Análisis de CVEs relevantes
   - Incidentes de la industria

3. **Enfoque defensivo primero**
   - Enseñar defensa antes que ataque
   - Explicar impacto de vulnerabilidades
   - Proporcionar mitigaciones claras

### Respuestas y Ayuda

1. **Explicaciones claras**

   - Lenguaje simple y directo
   - Analogías para conceptos complejos
   - Diagramas cuando sea útil

2. **Contexto de seguridad**

   - Siempre mencionar implicaciones de seguridad
   - Advertir sobre usos maliciosos
   - Enfatizar ética y legalidad

---

## 📚 Referencias Oficiales

- **OWASP**: https://owasp.org/
- **NIST Cybersecurity**: https://www.nist.gov/cybersecurity
- **MITRE ATT&CK**: https://attack.mitre.org/
- **CVE Database**: https://cve.mitre.org/
- **CS50 Cybersecurity**: https://cs50.harvard.edu/cybersecurity/
- **CyberChef**: https://gchq.github.io/CyberChef/
- **HackTheBox**: https://www.hackthebox.com/
- **TryHackMe**: https://tryhackme.com/

---

## 🔗 Enlaces Importantes

- **Repositorio**: [GitHub del Bootcamp]
- **Documentación general**: [\_docs/README.md](_docs/README.md)
- **Primera semana**: [bootcamp/week-01/README.md](bootcamp/week-01/README.md)

---

## ✅ Checklist para Nuevas Semanas

Cuando crees contenido para una nueva semana:

- [ ] Crear estructura de carpetas completa
- [ ] README.md con objetivos y estructura
- [ ] Material teórico en 1-teoria/
- [ ] Labs/ejercicios guiados en 2-ejercicios/
- [ ] Proyecto integrador en 3-proyecto/
- [ ] Recursos adicionales en 4-recursos/
- [ ] Glosario de términos en 5-glosario/
- [ ] Rúbrica de evaluación
- [ ] Advertencias de ética y legalidad donde aplique
- [ ] Verificar que los labs funcionan en entorno controlado
- [ ] Revisar progresión de dificultad

---

## 💡 Notas Finales

- **Prioridad**: Seguridad y ética sobre todo
- **Enfoque**: Aprendizaje práctico en entornos seguros
- **Objetivo**: Formar profesionales éticos de ciberseguridad
- **Filosofía**: Entender para defender, no para atacar

---

_Última actualización: Enero 2026_
_Versión: 1.0_
_Basado en CS50 Cybersecurity de Harvard_

<!-- uso-ia:inicio -->
## Uso de IA e integridad académica

- Toda semana nueva lleva el aviso de uso de IA en el proyecto y en la rúbrica, antes del primer `##`.
  Copia el bloque `uso-ia` de una semana existente y ajusta los enlaces.
- La norma está en `docs/uso-de-ia.md`. No la contradigas en enunciados ni rúbricas.
<!-- uso-ia:fin -->
