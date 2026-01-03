# 🌐 Introducción a la Ciberseguridad

## 🎯 Objetivos

- Comprender qué es la ciberseguridad y su alcance
- Conocer la historia y evolución de la seguridad informática
- Entender por qué la ciberseguridad es crítica en la actualidad
- Identificar las áreas principales de la ciberseguridad

---

## 📋 Contenido

### 1. ¿Qué es la Ciberseguridad?

La **ciberseguridad** es la práctica de proteger sistemas, redes, programas y datos de ataques digitales, daños o acceso no autorizado.

> **Definición NIST**: "La capacidad de proteger o defender el uso del ciberespacio de ciberataques."

#### Alcance de la Ciberseguridad

```
┌─────────────────────────────────────────────────────────────┐
│                    CIBERSEGURIDAD                           │
├─────────────────────────────────────────────────────────────┤
│  🖥️ Sistemas      │  🌐 Redes       │  📱 Dispositivos      │
│  💾 Datos         │  👤 Identidades │  ☁️ Cloud             │
│  📧 Comunicaciones│  🏢 Infraestructura│  🔐 Accesos        │
└─────────────────────────────────────────────────────────────┘
```

### 2. Breve Historia

| Década    | Evento                         | Impacto                                      |
| --------- | ------------------------------ | -------------------------------------------- |
| **1970s** | Creeper (primer "virus")       | Concepto de malware auto-replicante          |
| **1980s** | Morris Worm                    | Primer worm de internet, despertó conciencia |
| **1990s** | Primeros antivirus comerciales | Industria de seguridad emerge                |
| **2000s** | Ataques organizados, botnets   | Cibercrimen como negocio                     |
| **2010s** | APTs, ransomware masivo        | Amenazas patrocinadas por estados            |
| **2020s** | Supply chain attacks, AI       | Sofisticación extrema                        |

#### Casos Históricos Relevantes

**Morris Worm (1988)**

- Primer worm de internet
- Infectó ~6,000 computadoras (10% de internet)
- Resultó en la creación del CERT

**Stuxnet (2010)**

- Primer arma cibernética conocida
- Atacó centrífugas nucleares de Irán
- Demostró el poder de cyberwarfare

**WannaCry (2017)**

- Ransomware global
- Afectó 200,000+ sistemas en 150 países
- Hospitales, empresas, gobiernos

**SolarWinds (2020)**

- Supply chain attack
- Comprometió miles de organizaciones
- Agencias gubernamentales de EE.UU. afectadas

---

### 3. ¿Por qué es Importante Hoy?

#### El Panorama Actual

```
📊 Estadísticas (2024-2025):

• Costo global del cibercrimen: ~$10.5 trillones USD/año
• Ataque de ransomware cada 11 segundos
• 95% de brechas involucran error humano
• Tiempo promedio para detectar brecha: 197 días
• Escasez global de profesionales: 3.4 millones
```

#### Factores que Aumentan el Riesgo

1. **Transformación Digital**

   - Más sistemas conectados
   - Cloud computing
   - IoT (Internet of Things)

2. **Trabajo Remoto**

   - Perímetro de seguridad expandido
   - Redes domésticas menos seguras
   - Shadow IT

3. **Sofisticación de Ataques**

   - AI/ML en ataques
   - Ransomware-as-a-Service
   - Zero-day exploits

4. **Factor Humano**
   - Phishing cada vez más convincente
   - Falta de conciencia de seguridad
   - Insider threats

---

### 4. Áreas de la Ciberseguridad

```
                    ┌──────────────────────┐
                    │   CIBERSEGURIDAD     │
                    └──────────┬───────────┘
        ┌──────────────────────┼──────────────────────┐
        ▼                      ▼                      ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│   DEFENSIVA   │    │   OFENSIVA    │    │  GOVERNANCE   │
│   (Blue Team) │    │  (Red Team)   │    │  (GRC)        │
├───────────────┤    ├───────────────┤    ├───────────────┤
│ • SOC         │    │ • Pentesting  │    │ • Compliance  │
│ • IR          │    │ • Bug Bounty  │    │ • Políticas   │
│ • Threat Intel│    │ • Red Teaming │    │ • Risk Mgmt   │
│ • Hardening   │    │ • Vuln Research│   │ • Auditoría   │
└───────────────┘    └───────────────┘    └───────────────┘
```

#### Roles Comunes

| Rol                    | Descripción                    | Enfoque     |
| ---------------------- | ------------------------------ | ----------- |
| **SOC Analyst**        | Monitorea y responde a alertas | Defensivo   |
| **Penetration Tester** | Prueba seguridad de sistemas   | Ofensivo    |
| **Security Engineer**  | Diseña e implementa controles  | Técnico     |
| **Security Architect** | Diseña arquitecturas seguras   | Estratégico |
| **CISO**               | Lidera estrategia de seguridad | Ejecutivo   |
| **Incident Responder** | Maneja brechas de seguridad    | Reactivo    |
| **GRC Analyst**        | Cumplimiento y riesgos         | Governance  |

---

### 5. Frameworks y Estándares

#### NIST Cybersecurity Framework

```
┌────────────┐   ┌────────────┐   ┌────────────┐   ┌────────────┐   ┌────────────┐
│  IDENTIFY  │ → │  PROTECT   │ → │   DETECT   │ → │  RESPOND   │ → │  RECOVER   │
│            │   │            │   │            │   │            │   │            │
│ Qué tienes │   │ Cómo lo    │   │ Cómo sabes │   │ Qué haces  │   │ Cómo       │
│ y qué      │   │ proteges   │   │ si hay     │   │ cuando hay │   │ vuelves a  │
│ riesgos    │   │            │   │ problemas  │   │ incidente  │   │ la normal  │
└────────────┘   └────────────┘   └────────────┘   └────────────┘   └────────────┘
```

#### Otros Frameworks Importantes

| Framework        | Enfoque                   | Uso            |
| ---------------- | ------------------------- | -------------- |
| **ISO 27001**    | SGSI (Sistema de Gestión) | Certificación  |
| **CIS Controls** | Controles técnicos        | Implementación |
| **MITRE ATT&CK** | Tácticas de adversarios   | Threat Intel   |
| **OWASP**        | Seguridad de aplicaciones | Desarrollo     |

---

### 6. Mentalidad del Profesional de Seguridad

#### Principios Fundamentales

1. **Defense in Depth** (Defensa en profundidad)

   - Múltiples capas de seguridad
   - No depender de un solo control

2. **Least Privilege** (Mínimo privilegio)

   - Solo los accesos necesarios
   - Limitar el impacto de compromisos

3. **Zero Trust** (Confianza cero)

   - "Nunca confíes, siempre verifica"
   - Asumir que ya estás comprometido

4. **Security by Design**
   - Seguridad desde el inicio
   - No como ocurrencia tardía

#### El Ciclo de Seguridad

```
        ┌─────────────┐
        │   PREVENIR  │
        └──────┬──────┘
               ▼
┌──────────────────────────┐
│        DETECTAR          │
└──────────────────────────┘
               ▼
        ┌─────────────┐
        │  RESPONDER  │
        └──────┬──────┘
               ▼
        ┌─────────────┐
        │  RECUPERAR  │
        └──────┬──────┘
               ▼
        ┌─────────────┐
        │   MEJORAR   │◄──── Ciclo continuo
        └─────────────┘
```

---

## ⚠️ Ética en Ciberseguridad

> **IMPORTANTE**: El conocimiento de seguridad viene con responsabilidad.

### Código Ético

✅ **SÍ hacer:**

- Usar conocimientos para proteger
- Reportar vulnerabilidades responsablemente
- Obtener autorización antes de probar
- Respetar la privacidad de otros
- Compartir conocimiento para educar

❌ **NO hacer:**

- Acceder a sistemas sin autorización
- Explotar vulnerabilidades para beneficio personal
- Compartir datos de otros sin consentimiento
- Crear o distribuir malware
- Participar en actividades ilegales

---

## ✅ Checklist de Comprensión

- [ ] Puedo definir qué es la ciberseguridad
- [ ] Conozco al menos 3 eventos históricos importantes
- [ ] Entiendo por qué la ciberseguridad es crítica hoy
- [ ] Puedo nombrar las áreas principales de la disciplina
- [ ] Conozco el framework NIST básico
- [ ] Comprendo los principios éticos fundamentales

---

## 📚 Recursos Adicionales

### Lecturas Recomendadas

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [CS50 Cybersecurity - Lecture 0](https://cs50.harvard.edu/cybersecurity/)

### Videos

- CS50 Cybersecurity - Introduction
- History of Computer Viruses (YouTube)

---

## 🔗 Navegación

|          ⬅️ Anterior          |          Siguiente ➡️          |
| :---------------------------: | :----------------------------: |
| [README Semana](../README.md) | [Triada CIA](02-triada-cia.md) |
