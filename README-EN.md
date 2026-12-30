<p align="center">
  <img src="_assets/bootcamp-header.svg" alt="Cybersecurity Bootcamp" width="800">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/weeks-16-yellow.svg" alt="16 Weeks"></a>
  <a href="#"><img src="https://img.shields.io/badge/hours-160-orange.svg" alt="160 Hours"></a>
  <a href="#"><img src="https://img.shields.io/badge/CS50-Cybersecurity-00A67E?logo=harvard&logoColor=white" alt="CS50 Cybersecurity"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/🇪🇸_Español-0969DA?style=for-the-badge&logoColor=white" alt="Spanish Version"></a>
</p>

---

> 🚧 **Under construction: 15 of 16 weeks published.** Weeks 01 to 10 and 12 to 16 are available today; the rest are pending and their syllabus may change.

## 📋 Description

Intensive **16-week** bootcamp (10 hours per week, 160 hours in total) focused on **Cybersecurity** from fundamentals to intermediate level. Based on **Harvard's CS50 Cybersecurity** content, designed to train ethical professionals capable of protecting systems, data, and networks.

### 🎯 Objectives

Upon completing the bootcamp, students will be able to:

- ✅ Understand the CIA triad (Confidentiality, Integrity, Availability)
- ✅ Secure accounts with robust authentication and MFA
- ✅ Understand symmetric and asymmetric cryptography
- ✅ Identify and mitigate common vulnerabilities (OWASP Top 10:2025)
- ✅ Configure secure networks (Wi-Fi, VPN, firewalls)
- ✅ Recognize and prevent social engineering and phishing attacks
- ✅ Protect personal and corporate privacy
- ✅ Perform basic security analysis and ethical pentesting
- ✅ Respond to security incidents
- ✅ Participate in basic CTF (Capture The Flag) challenges

### 🛡️ Why Cybersecurity?

> **Learn to defend before attacking** - Ethics and legality from day 1.

Cybersecurity is one of the most in-demand and critical fields in technology. This bootcamp teaches both attacker and defender perspectives, always in controlled environments with emphasis on professional ethics. Students will learn tools and techniques used in the real industry.

### 🧭 Relationship with Ethical Hacking

This bootcamp covers **defense**: preventing, detecting, mitigating and responding. The [Ethical Hacking Bootcamp](https://github.com/ergrato-dev/bc-hacking-etico) (in Spanish) covers **authorized attacks** in a lab and how to report them.

- **Suggested order**: this one first, then Ethical Hacking. It is a recommendation, not a requirement.
- **Shared topics**: OWASP Top 10, CVE/CVSS, APIs, containers, cloud and LLMs appear in both. Here you study them to mitigate and prioritize; there, to exploit them in a lab and report them.
- **Pentesting and CTF**: this bootcamp introduces them; Ethical Hacking goes deeper.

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

| Stage | Weeks | Hours | Main topics |
| --- | --- | --- | --- |
| **Fundamentals** | 1-3 | 30h | CIA triad, threat modeling, accounts, phishing |
| **Cryptography** | 4-6 | 30h | Hashing, symmetric and asymmetric encryption, PKI |
| **Networks** | 7-8 | 20h | Wi-Fi, VPN, SSH, firewalls, TLS, post-quantum transition |
| **Software** | 9-10 | 20h | SQL injection, XSS, CSRF, OWASP Top 10:2025, APIs |
| **Systems and Vulnerabilities** | 11-12 | 20h | Malware, hardening, CVE/CVSS, supply chain |
| **Privacy and Response** | 13-14 | 20h | Personal data, logs, incident response |
| **Modern Environments** | 15 | 10h | Containers, cloud, LLM applications |
| **Final Project and CTF** | 16 | 10h | Capstone project, Capture The Flag |

**Total: 16 weeks** | **160 hours** of intensive training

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

| Week | Topic | Main content |
| --- | --- | --- |
| [01](bootcamp/week-01/README.md) | [Introduction and Fundamentals](bootcamp/week-01/README.md) | CIA triad, threat modeling, risk analysis |
| [02](bootcamp/week-02/README.md) | [Account Security](bootcamp/week-02/README.md) | Passwords, password managers, 2FA/MFA, passkeys |
| [03](bootcamp/week-03/README.md) | [Phishing and Social Engineering](bootcamp/week-03/README.md) | Phishing, pretexting, AI-enabled fraud, incident reporting |
| [04](bootcamp/week-04/README.md) | [Hashing](bootcamp/week-04/README.md) | Cryptographic hash functions, salting, rainbow tables, password storage |
| [05](bootcamp/week-05/README.md) | [Symmetric Encryption](bootcamp/week-05/README.md) | AES, authenticated modes, disk encryption, data at rest |
| [06](bootcamp/week-06/README.md) | [Asymmetric Encryption and PKI](bootcamp/week-06/README.md) | RSA, Diffie-Hellman, digital signatures, certificates |
| [07](bootcamp/week-07/README.md) | [Secure Networks](bootcamp/week-07/README.md) | Wi-Fi (WPA2/WPA3), VPN, SSH, firewalls, secure DNS |
| [08](bootcamp/week-08/README.md) | [HTTPS/TLS and Post-Quantum Transition](bootcamp/week-08/README.md) | TLS, data in transit, ML-KEM and ML-DSA (FIPS 203 and 204) |
| [09](bootcamp/week-09/README.md) | [Software Security I](bootcamp/week-09/README.md) | SQL injection, XSS, CSRF: detection and mitigation |
| [10](bootcamp/week-10/README.md) | [Software Security II](bootcamp/week-10/README.md) | OWASP Top 10:2025, access control, APIs |
| 11 | System Security | Malware, DDoS, buffer overflow, basic reverse engineering, hardening |
| [12](bootcamp/week-12/README.md) | [Vulnerabilities and Supply Chain](bootcamp/week-12/README.md) | CVE/CVSS, prioritization, dependencies, SBOM |
| [13](bootcamp/week-13/README.md) | [Privacy](bootcamp/week-13/README.md) | Tracking, cookies, fingerprinting, Tor, Colombian Law 1581 of 2012 |
| [14](bootcamp/week-14/README.md) | [Incident Detection and Response](bootcamp/week-14/README.md) | Logs, alerts, containment, recovery, lessons learned |
| [15](bootcamp/week-15/README.md) | [Containers, Cloud and LLMs](bootcamp/week-15/README.md) | Isolation, permissions, secrets, OWASP Top 10 for LLM Applications 2025 |
| [16](bootcamp/week-16/README.md) | [Final Project and CTF](bootcamp/week-16/README.md) | Capstone project, basic pentesting, Capture The Flag, presentation |

Progress index: [bootcamp/README.md](bootcamp/README.md) (in Spanish).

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
git clone https://github.com/ergrato-dev/bc-cybersecurity.git
cd bc-cybersecurity
```

### 2. Enter the Practice Environment

```bash
docker compose -f labs/compose.yaml run --rm lab
```

The first run builds the image. Details in [labs/README.md](labs/README.md) (in Spanish).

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

### Time Distribution (10h/week)

- **Theory**: 3 hours
- **Labs/Exercises**: 3.5 hours
- **Project**: 3.5 hours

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

- 💬 **Discussions**: [GitHub Discussions](https://github.com/ergrato-dev/bc-cybersecurity/discussions)
- 🐛 **Issues**: [GitHub Issues](https://github.com/ergrato-dev/bc-cybersecurity/issues)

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
  <a href="https://github.com/ergrato-dev/bc-cybersecurity/issues">Report Issue</a> •
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
  Made with ❤️ for the cybersecurity community
</p>
