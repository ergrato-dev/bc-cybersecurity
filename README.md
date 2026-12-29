<p align="center">
  <img src="_assets/bootcamp-header.svg" alt="Bootcamp Cybersecurity" width="800">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/semanas-8-yellow.svg" alt="8 Semanas"></a>
  <a href="#"><img src="https://img.shields.io/badge/horas-48-orange.svg" alt="48 Horas"></a>
  <a href="#"><img src="https://img.shields.io/badge/CS50-Cybersecurity-00A67E?logo=harvard&logoColor=white" alt="CS50 Cybersecurity"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="README-EN.md"><img src="https://img.shields.io/badge/🇺🇸_English-0969DA?style=for-the-badge&logoColor=white" alt="English Version"></a>
</p>

---

> 🚧 **En construcción: 1 de 8 semanas publicadas.** Hoy está disponible la semana 01; el resto está pendiente y su temario puede cambiar.

## 📋 Descripción

Bootcamp intensivo de **8 semanas (2 meses)** enfocado en **Ciberseguridad** desde los fundamentos hasta nivel intermedio. Basado en el contenido de **CS50 Cybersecurity de Harvard**, diseñado para formar profesionales éticos capaces de proteger sistemas, datos y redes.

### 🎯 Objetivos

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

### 🛡️ ¿Por qué Ciberseguridad?

> **Aprende a defender antes de atacar** - Ética y legalidad desde el día 1.

La ciberseguridad es uno de los campos más demandados y críticos de la tecnología. Este bootcamp enseña tanto la perspectiva del atacante como la del defensor, siempre en entornos controlados y con énfasis en la ética profesional. Los estudiantes aprenderán herramientas y técnicas usadas en la industria real.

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

|         Etapa          | Semanas | Horas | Temas Principales                                    |
| :--------------------: | :-----: | :---: | ---------------------------------------------------- |
|    **Fundamentos**     |   1-2   |  12h  | Triada CIA, threat modeling, autenticación, phishing |
| **Criptografía/Datos** |   3-4   |  12h  | Hashing, cifrado simétrico/asimétrico, PKI           |
|  **Sistemas y Redes**  |    5    |  6h   | Wi-Fi, HTTPS/TLS, VPN, firewalls, malware            |
| **Seguridad Software** |   6-7   |  12h  | SQL injection, XSS, OWASP Top 10, privacidad         |
| **Proyecto Final/CTF** |    8    |  6h   | Proyecto integrador, Capture The Flag                |

**Total: 8 semanas** | **48 horas** de formación intensiva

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

| Semana | Tema                           | Contenido Principal                                               |
| :----: | ------------------------------ | ----------------------------------------------------------------- |
| **01** | Introducción y Fundamentos     | Triada CIA, threat modeling, análisis de riesgos                  |
| **02** | Securing Accounts              | Autenticación, contraseñas, 2FA/MFA, phishing, social engineering |
| **03** | Securing Data I                | Hashing, funciones hash criptográficas, rainbow tables            |
| **04** | Securing Data II               | Criptografía asimétrica, RSA, Diffie-Hellman, firmas digitales    |
| **05** | Securing Systems               | Wi-Fi, HTTPS/TLS, VPN, SSH, firewalls, malware, DDoS              |
| **06** | Securing Software I            | SQL Injection, XSS, CSRF, OWASP Top 10                            |
| **07** | Securing Software II + Privacy | Buffer overflow, CVE/CVSS, tracking, cookies, ToR                 |
| **08** | Proyecto Final + CTF           | Proyecto integrador, Capture The Flag práctico                    |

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
git clone https://github.com/tu-usuario/bc-cybersecurity.git
cd bc-cybersecurity
```

### 2. Configurar Entorno de Labs

```bash
# Levantar entornos de práctica
cd labs
docker compose up -d

# Verificar servicios
docker compose ps
```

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

### Distribución del Tiempo (6h/semana)

- **Teoría**: 1.5-2 horas
- **Labs/Ejercicios**: 2.5-3 horas
- **Proyecto**: 1.5-2 horas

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

- 💬 **Discussions**: [GitHub Discussions](https://github.com/tu-usuario/bc-cybersecurity/discussions)
- 🐛 **Issues**: [GitHub Issues](https://github.com/tu-usuario/bc-cybersecurity/issues)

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
  <a href="https://github.com/tu-usuario/bc-cybersecurity/issues">Reportar Issue</a> •
  <a href="CONTRIBUTING.md">Contribuir</a>
</p>

<p align="center">
  Hecho con ❤️ para la comunidad de ciberseguridad
</p>
