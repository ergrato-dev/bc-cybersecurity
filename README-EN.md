<p align="center">
  <img src="_assets/bootcamp-header.svg" alt="Cybersecurity Bootcamp" width="800">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/weeks-8-yellow.svg" alt="8 Weeks"></a>
  <a href="#"><img src="https://img.shields.io/badge/hours-48-orange.svg" alt="48 Hours"></a>
  <a href="#"><img src="https://img.shields.io/badge/CS50-Cybersecurity-00A67E?logo=harvard&logoColor=white" alt="CS50 Cybersecurity"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/🇪🇸_Español-0969DA?style=for-the-badge&logoColor=white" alt="Spanish Version"></a>
</p>

---

> 🚧 **Under construction: 1 of 8 weeks published.** Week 01 is available today; the rest are pending and their syllabus may change.

## 📋 Description

Intensive **8-week (2 months)** bootcamp focused on **Cybersecurity** from fundamentals to intermediate level. Based on **Harvard's CS50 Cybersecurity** content, designed to train ethical professionals capable of protecting systems, data, and networks.

### 🎯 Objectives

Upon completing the bootcamp, students will be able to:

- ✅ Understand the CIA triad (Confidentiality, Integrity, Availability)
- ✅ Secure accounts with robust authentication and MFA
- ✅ Understand symmetric and asymmetric cryptography
- ✅ Identify and mitigate common vulnerabilities (OWASP Top 10)
- ✅ Configure secure networks (Wi-Fi, VPN, firewalls)
- ✅ Recognize and prevent social engineering and phishing attacks
- ✅ Protect personal and corporate privacy
- ✅ Perform basic security analysis and ethical pentesting
- ✅ Respond to security incidents
- ✅ Participate in basic CTF (Capture The Flag) challenges

### 🛡️ Why Cybersecurity?

> **Learn to defend before attacking** - Ethics and legality from day 1.

Cybersecurity is one of the most in-demand and critical fields in technology. This bootcamp teaches both attacker and defender perspectives, always in controlled environments with emphasis on professional ethics. Students will learn tools and techniques used in the real industry.

---

<!-- uso-ia:inicio -->
## 🤖 AI Use and Academic Integrity

> [!IMPORTANT]
> **You may use AI, but you must disclose and cite it.** Every submission includes a `USO-IA.md` file,
> even if you did not use AI. Submissions without it are not graded. Concealing AI use is treated as
> plagiarism.

- 📜 [AI use policy](docs/uso-de-ia.md) (in Spanish): what to disclose, how to cite it and how it affects grading.
- 📝 [`USO-IA.md` template](docs/plantillas/USO-IA.md) (in Spanish): copy it into every submission.

This material was developed with the assistance of generative AI. The bootcamp author is responsible for its content.
<!-- uso-ia:fin -->

---

## 🗓️ Bootcamp Structure

|         Stage          | Weeks | Hours | Main Topics                                          |
| :--------------------: | :---: | :---: | ---------------------------------------------------- |
|    **Fundamentals**    |  1-2  |  12h  | CIA triad, threat modeling, authentication, phishing |
| **Cryptography/Data**  |  3-4  |  12h  | Hashing, symmetric/asymmetric encryption, PKI        |
| **Systems & Networks** |   5   |  6h   | Wi-Fi, HTTPS/TLS, VPN, firewalls, malware            |
| **Software Security**  |  6-7  |  12h  | SQL injection, XSS, OWASP Top 10, privacy            |
| **Final Project/CTF**  |   8   |  6h   | Capstone project, Capture The Flag                   |

**Total: 8 weeks** | **48 hours** of intensive training

---

## 📚 Weekly Content

Each week includes:

```
bootcamp/week-XX/
├── README.md                 # Description and objectives
├── rubrica-evaluacion.md     # Evaluation criteria
├── 0-assets/                 # Images and diagrams
├── 1-teoria/                 # Theoretical material
├── 2-ejercicios/             # Labs and guided exercises
├── 3-proyecto/               # Weekly project
├── 4-recursos/               # Additional resources
│   ├── ebooks-free/
│   ├── videografia/
│   └── webgrafia/
└── 5-glosario/               # Key terms
```

### 📅 Weekly Detail

|  Week  | Topic                          | Main Content                                                     |
| :----: | ------------------------------ | ---------------------------------------------------------------- |
| **01** | Introduction & Fundamentals    | CIA triad, threat modeling, risk analysis                        |
| **02** | Securing Accounts              | Authentication, passwords, 2FA/MFA, phishing, social engineering |
| **03** | Securing Data I                | Hashing, cryptographic hash functions, rainbow tables            |
| **04** | Securing Data II               | Asymmetric cryptography, RSA, Diffie-Hellman, digital signatures |
| **05** | Securing Systems               | Wi-Fi, HTTPS/TLS, VPN, SSH, firewalls, malware, DDoS             |
| **06** | Securing Software I            | SQL Injection, XSS, CSRF, OWASP Top 10                           |
| **07** | Securing Software II + Privacy | Buffer overflow, CVE/CVSS, tracking, cookies, ToR                |
| **08** | Final Project + CTF            | Capstone project, practical Capture The Flag                     |

### 🔑 Key Components

- 📖 **Theory**: Security concepts with real-world cases
- 🔬 **Labs**: Practical exercises in controlled environments
- 📝 **Assessment**: Knowledge, performance, and product evidence
- 🎓 **Resources**: Glossaries, OWASP, NIST, MITRE references

---

## 🛠️ Tech Stack

| Tool           | Use                            |
| -------------- | ------------------------------ |
| Linux          | Primary operating system       |
| Docker         | Isolated practice environments |
| nmap           | Network and port scanning      |
| Wireshark      | Traffic analysis               |
| Burp Suite     | Web application testing        |
| hashcat / john | Hash cracking                  |
| OpenSSL        | Cryptography and certificates  |
| Metasploit     | Pentesting framework           |
| Python         | Security scripting             |

**Practice environments**: Docker + DVWA, OWASP Juice Shop, Metasploitable

⚠️ **IMPORTANT**: All practices are performed in controlled environments. **NEVER** attack systems without explicit authorization.

---

## 🚀 Quick Start

### Prerequisites

- **Docker** and **Docker Compose** installed
- **Git** for version control
- **VS Code** (recommended) with extensions
- Modern browser (Chrome, Firefox)
- Basic terminal/command line knowledge

### 1. Clone the Repository

```bash
git clone https://github.com/your-user/bc-cybersecurity.git
cd bc-cybersecurity
```

### 2. Set Up Lab Environment

```bash
# Start practice environments
cd labs
docker compose up -d

# Verify services
docker compose ps
```

### 3. Navigate to Current Week

```bash
cd bootcamp/week-01
```

### 4. Follow Instructions

Each week contains a `README.md` with detailed instructions.

---

## 📊 Learning Methodology

### Teaching Strategies

- 🎯 **Problem-Based Learning**: Real security scenarios
- 🔬 **Hands-On Labs**: Practice in controlled environments
- 🏴 **CTF (Capture The Flag)**: Gamified challenges
- 📰 **Case Studies**: Analysis of real security breaches
- ⚔️ **Red Team vs Blue Team**: Attack and defense exercises

### Time Distribution (6h/week)

- **Theory**: 1.5-2 hours
- **Labs/Exercises**: 2.5-3 hours
- **Project**: 1.5-2 hours

### Assessment

Each week includes three types of evidence:

1. **Knowledge 🧠** (30%): Quizzes and theoretical assessments
2. **Performance 💪** (40%): Completed practical labs
3. **Product 📦** (30%): Functional project deliverable

**Passing criteria**: Minimum 70% in each type of evidence

---

## 🤝 Contributing

Contributions are welcome! This is an open-source educational project.

### How to Contribute

1. Read the [Contributing Guide](CONTRIBUTING.md)
2. Review the [Code of Conduct](CODE_OF_CONDUCT.md)
3. Fork the repository
4. Create your branch (`git checkout -b feature/new-feature`)
5. Commit with [Conventional Commits](https://www.conventionalcommits.org/) (`git commit -m 'feat: add new lab'`)
6. Push to the branch (`git push origin feature/new-feature`)
7. Open a Pull Request

### 📋 Contribution Areas

- 🔬 Additional labs and exercises
- 📚 Documentation improvements
- 🐛 Bug fixes
- 🎨 Attack/defense diagrams (SVG)
- 🌐 Translations
- 📹 Video tutorials

---

## 📞 Support

- 💬 **Discussions**: [GitHub Discussions](https://github.com/your-user/bc-cybersecurity/discussions)
- 🐛 **Issues**: [GitHub Issues](https://github.com/your-user/bc-cybersecurity/issues)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🏆 Acknowledgments

- [CS50 Cybersecurity](https://cs50.harvard.edu/cybersecurity/) - Base course content
- [OWASP](https://owasp.org/) - Application security resources
- [NIST](https://www.nist.gov/cybersecurity) - Frameworks and standards
- [MITRE ATT&CK](https://attack.mitre.org/) - Adversary knowledge base
- [HackTheBox](https://www.hackthebox.com/) & [TryHackMe](https://tryhackme.com/) - Practice platforms
- Cybersecurity Community - For sharing knowledge
- All contributors

---

## 📚 Additional Documentation

- [🤖 Copilot Instructions](.github/copilot-instructions.md)
- [🤝 Contributing Guide](CONTRIBUTING.md)
- [📜 Code of Conduct](CODE_OF_CONDUCT.md)
- [🔒 Security Policy](SECURITY.md)

---

<p align="center">
  <strong>🛡️ Cybersecurity Bootcamp</strong><br>
  <em>Learn to defend, understand to protect</em>
</p>

<p align="center">
  <a href="bootcamp/week-01">Start Week 1</a> •
  <a href="_docs">View Documentation</a> •
  <a href="https://github.com/your-user/bc-cybersecurity/issues">Report Issue</a> •
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
  Made with ❤️ for the cybersecurity community
</p>
