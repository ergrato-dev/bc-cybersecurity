<p align="center">
  <img src="_assets/bootcamp-header.svg" alt="Bootcamp Cybersecurity" width="800">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/semanas-16-yellow.svg" alt="16 Semanas"></a>
  <a href="#"><img src="https://img.shields.io/badge/horas-160-orange.svg" alt="160 Horas"></a>
  <a href="#"><img src="https://img.shields.io/badge/CS50-Cybersecurity-00A67E?logo=harvard&logoColor=white" alt="CS50 Cybersecurity"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="README-EN.md"><img src="https://img.shields.io/badge/🇺🇸_English-0969DA?style=for-the-badge&logoColor=white" alt="English Version"></a>
</p>

---

> 🚧 **En construcción: 15 de 16 semanas publicadas.** Hoy están disponibles las semanas 01 a 10 y 12 a 16; el resto está pendiente y su temario puede cambiar.

## 📋 Descripción

Bootcamp intensivo de **16 semanas (10 horas por semana, 160 horas en total)** enfocado en **Ciberseguridad** desde los fundamentos hasta nivel intermedio. Basado en el contenido de **CS50 Cybersecurity de Harvard**, diseñado para formar profesionales éticos capaces de proteger sistemas, datos y redes.

### 🎯 Objetivos

Al finalizar el bootcamp, los estudiantes serán capaces de:

- ✅ Comprender la triada CIA (Confidencialidad, Integridad, Disponibilidad)
- ✅ Asegurar cuentas con autenticación robusta y MFA
- ✅ Entender criptografía simétrica y asimétrica
- ✅ Identificar y mitigar vulnerabilidades comunes (OWASP Top 10:2025)
- ✅ Configurar redes seguras (Wi-Fi, VPN, firewalls)
- ✅ Reconocer y prevenir ataques de ingeniería social y phishing
- ✅ Proteger la privacidad personal y corporativa
- ✅ Realizar análisis básico de seguridad y pentesting ético
- ✅ Responder a incidentes de seguridad
- ✅ Participar en CTF (Capture The Flag) básicos

### 🛡️ ¿Por qué Ciberseguridad?

> **Aprende a defender antes de atacar** - Ética y legalidad desde el día 1.

La ciberseguridad es uno de los campos más demandados y críticos de la tecnología. Este bootcamp enseña tanto la perspectiva del atacante como la del defensor, siempre en entornos controlados y con énfasis en la ética profesional. Los estudiantes aprenderán herramientas y técnicas usadas en la industria real.

### 🧭 Relación con Hacking Ético

Este bootcamp cubre la **defensa**: prevenir, detectar, mitigar y responder. [Bootcamp Hacking Ético](https://github.com/ergrato-dev/bc-hacking-etico) cubre el **ataque autorizado** en laboratorio y su reporte.

- **Orden sugerido**: primero este, después Hacking Ético. Es una recomendación, no un requisito.
- **Temas compartidos**: OWASP Top 10, CVE/CVSS, APIs, contenedores, nube y LLM aparecen en ambos. Aquí se estudian para mitigar y priorizar; allá, para explotar en laboratorio y reportar.
- **Pentesting y CTF**: aquí son una introducción; en Hacking Ético se profundizan.

---

<!-- uso-ia:inicio -->
## 🤖 Uso de IA e integridad académica

> [!IMPORTANT]
> **Puedes usar IA, pero es obligatorio declararla y citarla.** Toda entrega incluye un archivo
> `USO-IA.md`, también si no usaste IA. Sin esa declaración, la entrega no se evalúa. Ocultar el uso de
> IA se trata como plagio.

- 📜 [Política de uso de IA](docs/uso-de-ia.md): qué se declara, cómo se cita y cómo afecta la evaluación.
- 📝 [Plantilla `USO-IA.md`](docs/plantillas/USO-IA.md): cópiala en cada entrega.

Este material se elaboró con asistencia de IA generativa. El autor del bootcamp responde por su contenido.
<!-- uso-ia:fin -->

---

## 🗓️ Estructura del Bootcamp

| Etapa | Semanas | Horas | Temas principales |
| --- | --- | --- | --- |
| **Fundamentos** | 1-3 | 30h | Triada CIA, threat modeling, cuentas, phishing |
| **Criptografía** | 4-6 | 30h | Hashing, cifrado simétrico y asimétrico, PKI |
| **Redes** | 7-8 | 20h | Wi-Fi, VPN, SSH, firewalls, TLS, transición poscuántica |
| **Software** | 9-10 | 20h | SQL injection, XSS, CSRF, OWASP Top 10:2025, APIs |
| **Sistemas y vulnerabilidades** | 11-12 | 20h | Malware, hardening, CVE/CVSS, cadena de suministro |
| **Privacidad y respuesta** | 13-14 | 20h | Datos personales, registros, respuesta a incidentes |
| **Entornos modernos** | 15 | 10h | Contenedores, nube, aplicaciones con LLM |
| **Proyecto final y CTF** | 16 | 10h | Proyecto integrador, Capture The Flag |

**Total: 16 semanas** | **160 horas** de formación intensiva

---

## 📚 Contenido por Semana

Cada semana incluye:

```
bootcamp/week-XX/
├── README.md                 # Descripción y objetivos
├── rubrica-evaluacion.md     # Criterios de evaluación
├── 0-assets/                 # Imágenes y diagramas
├── 1-teoria/                 # Material teórico
├── 2-ejercicios/             # Labs y ejercicios guiados
├── 3-proyecto/               # Proyecto semanal
├── 4-recursos/               # Recursos adicionales
│   ├── ebooks-free/
│   ├── videografia/
│   └── webgrafia/
└── 5-glosario/               # Términos clave
```

### 📅 Detalle Semanal

| Semana | Tema | Contenido principal |
| --- | --- | --- |
| [01](bootcamp/week-01/README.md) | [Introducción y fundamentos](bootcamp/week-01/README.md) | Triada CIA, threat modeling, análisis de riesgos |
| [02](bootcamp/week-02/README.md) | [Seguridad de cuentas](bootcamp/week-02/README.md) | Contraseñas, gestores de contraseñas, 2FA/MFA, passkeys |
| [03](bootcamp/week-03/README.md) | [Phishing e ingeniería social](bootcamp/week-03/README.md) | Phishing, pretexting, fraude con IA, reporte de incidentes |
| [04](bootcamp/week-04/README.md) | [Hashing](bootcamp/week-04/README.md) | Funciones hash criptográficas, sal, rainbow tables, almacenamiento de contraseñas |
| [05](bootcamp/week-05/README.md) | [Cifrado simétrico](bootcamp/week-05/README.md) | AES, modos autenticados, cifrado de disco, datos en reposo |
| [06](bootcamp/week-06/README.md) | [Cifrado asimétrico y PKI](bootcamp/week-06/README.md) | RSA, Diffie-Hellman, firmas digitales, certificados |
| [07](bootcamp/week-07/README.md) | [Redes seguras](bootcamp/week-07/README.md) | Wi-Fi (WPA2/WPA3), VPN, SSH, firewalls, DNS seguro |
| [08](bootcamp/week-08/README.md) | [HTTPS/TLS y transición poscuántica](bootcamp/week-08/README.md) | TLS, datos en tránsito, ML-KEM y ML-DSA (FIPS 203 y 204) |
| [09](bootcamp/week-09/README.md) | [Seguridad de software I](bootcamp/week-09/README.md) | SQL injection, XSS, CSRF: detección y mitigación |
| [10](bootcamp/week-10/README.md) | [Seguridad de software II](bootcamp/week-10/README.md) | OWASP Top 10:2025, control de acceso, APIs |
| 11 | Seguridad de sistemas | Malware, DDoS, buffer overflow, reverse engineering básico, hardening |
| [12](bootcamp/week-12/README.md) | [Vulnerabilidades y cadena de suministro](bootcamp/week-12/README.md) | CVE/CVSS, priorización, dependencias, SBOM |
| [13](bootcamp/week-13/README.md) | [Privacidad](bootcamp/week-13/README.md) | Tracking, cookies, fingerprinting, Tor, Ley 1581 de 2012 (Colombia) |
| [14](bootcamp/week-14/README.md) | [Detección y respuesta a incidentes](bootcamp/week-14/README.md) | Registros, alertas, contención, recuperación, lecciones aprendidas |
| [15](bootcamp/week-15/README.md) | [Contenedores, nube y LLM](bootcamp/week-15/README.md) | Aislamiento, permisos, secretos, OWASP Top 10 for LLM Applications 2025 |
| [16](bootcamp/week-16/README.md) | [Proyecto final y CTF](bootcamp/week-16/README.md) | Proyecto integrador, pentesting básico, Capture The Flag, sustentación |

Índice de avance: [bootcamp/README.md](bootcamp/README.md).

### 🔑 Componentes Clave

- 📖 **Teoría**: Conceptos de seguridad con casos reales
- 🔬 **Labs**: Ejercicios prácticos en entornos controlados
- 📝 **Evaluación**: Evidencias de conocimiento, desempeño y producto
- 🎓 **Recursos**: Glosarios, referencias OWASP, NIST, MITRE

---

## 🛠️ Stack Tecnológico

| Herramienta    | Uso                           |
| -------------- | ----------------------------- |
| Linux          | Sistema operativo principal   |
| Docker         | Entornos de práctica aislados |
| nmap           | Escaneo de redes y puertos    |
| Wireshark      | Análisis de tráfico           |
| Burp Suite     | Testing de aplicaciones web   |
| hashcat / john | Cracking de hashes            |
| OpenSSL        | Criptografía y certificados   |
| Metasploit     | Framework de pentesting       |
| Python         | Scripting de seguridad        |

**Entornos de práctica**: Docker + DVWA, OWASP Juice Shop, Metasploitable

⚠️ **IMPORTANTE**: Todas las prácticas se realizan en entornos controlados. **NUNCA** atacar sistemas sin autorización explícita.

---

## 🚀 Inicio Rápido

### Prerrequisitos

- **Docker** y **Docker Compose** instalados
- **Git** para control de versiones
- **VS Code** (recomendado) con extensiones
- Navegador moderno (Chrome, Firefox)
- Conocimientos básicos de terminal/línea de comandos

### 1. Clonar el Repositorio

```bash
git clone https://github.com/ergrato-dev/bc-cybersecurity.git
cd bc-cybersecurity
```

### 2. Entrar al Entorno de Prácticas

```bash
docker compose -f labs/compose.yaml run --rm lab
```

La primera vez construye la imagen. Detalles en [labs/README.md](labs/README.md).

### 3. Navegar a la Semana Actual

```bash
cd bootcamp/week-01
```

### 4. Seguir las Instrucciones

Cada semana contiene un `README.md` con instrucciones detalladas.

---

## 📊 Metodología de Aprendizaje

### Estrategias Didácticas

- 🎯 **Aprendizaje Basado en Problemas**: Escenarios reales de seguridad
- 🔬 **Labs Hands-On**: Práctica en entornos controlados
- 🏴 **CTF (Capture The Flag)**: Desafíos gamificados
- 📰 **Case Studies**: Análisis de brechas de seguridad reales
- ⚔️ **Red Team vs Blue Team**: Ejercicios de ataque y defensa

### Distribución del Tiempo (10h/semana)

- **Teoría**: 3 horas
- **Labs/Ejercicios**: 3.5 horas
- **Proyecto**: 3.5 horas

### Evaluación

Cada semana incluye tres tipos de evidencias:

1. **Conocimiento 🧠** (30%): Cuestionarios y evaluaciones teóricas
2. **Desempeño 💪** (40%): Labs prácticos completados
3. **Producto 📦** (30%): Proyecto entregable funcional

**Criterio de aprobación**: Mínimo 70% en cada tipo de evidencia

---

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Este es un proyecto educativo de código abierto.

### Cómo Contribuir

1. Lee la [Guía de Contribución](CONTRIBUTING.md)
2. Revisa el [Código de Conducta](CODE_OF_CONDUCT.md)
3. Fork del repositorio
4. Crea tu rama (`git checkout -b feature/nueva-funcionalidad`)
5. Commit con [Conventional Commits](https://www.conventionalcommits.org/) (`git commit -m 'feat: add new lab'`)
6. Push a la rama (`git push origin feature/nueva-funcionalidad`)
7. Abre un Pull Request

### 📋 Áreas de Contribución

- 🔬 Labs y ejercicios adicionales
- 📚 Mejoras en documentación
- 🐛 Corrección de errores
- 🎨 Diagramas de ataques/defensas (SVG)
- 🌐 Traducciones
- 📹 Videos tutoriales

---

## 📞 Soporte

- 💬 **Discussions**: [GitHub Discussions](https://github.com/ergrato-dev/bc-cybersecurity/discussions)
- 🐛 **Issues**: [GitHub Issues](https://github.com/ergrato-dev/bc-cybersecurity/issues)

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

---

## 🏆 Agradecimientos

- [CS50 Cybersecurity](https://cs50.harvard.edu/cybersecurity/) - Contenido base del curso
- [OWASP](https://owasp.org/) - Recursos de seguridad de aplicaciones
- [NIST](https://www.nist.gov/cybersecurity) - Frameworks y estándares
- [MITRE ATT&CK](https://attack.mitre.org/) - Base de conocimiento de adversarios
- [HackTheBox](https://www.hackthebox.com/) & [TryHackMe](https://tryhackme.com/) - Plataformas de práctica
- Comunidad de Ciberseguridad - Por compartir conocimiento
- Todos los contribuidores

---

## 📚 Documentación Adicional

- [🤖 Instrucciones de Copilot](.github/copilot-instructions.md)
- [🤝 Guía de Contribución](CONTRIBUTING.md)
- [📜 Código de Conducta](CODE_OF_CONDUCT.md)
- [🔒 Política de Seguridad](SECURITY.md)

---

<p align="center">
  <strong>🛡️ Bootcamp Cybersecurity</strong><br>
  <em>Aprende a defender, entiende para proteger</em>
</p>

<p align="center">
  <a href="bootcamp/week-01">Comenzar Semana 1</a> •
  <a href="_docs">Ver Documentación</a> •
  <a href="https://github.com/ergrato-dev/bc-cybersecurity/issues">Reportar Issue</a> •
  <a href="CONTRIBUTING.md">Contribuir</a>
</p>

<p align="center">
  Hecho con ❤️ para la comunidad de ciberseguridad
</p>
