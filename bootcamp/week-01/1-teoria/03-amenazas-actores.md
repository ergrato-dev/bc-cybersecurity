# 🎭 Amenazas y Actores Maliciosos

## 🎯 Objetivos

- Identificar los diferentes tipos de amenazas en ciberseguridad
- Conocer los principales actores maliciosos (threat actors)
- Entender las motivaciones detrás de los ataques
- Clasificar amenazas según su vector y origen

---

## 📋 Contenido

### 1. ¿Qué es una Amenaza?

> Una **amenaza** (threat) es cualquier circunstancia o evento con el potencial de causar daño a un sistema, organización o individuo.

#### Componentes de una Amenaza

```
┌─────────────────────────────────────────────────────────────┐
│                      AMENAZA                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   THREAT ACTOR  ──►  VECTOR  ──►  VULNERABILIDAD  ──►  DAÑO│
│   (Quién)           (Cómo)        (Dónde)            (Qué) │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

- **Threat Actor**: Quien ejecuta la amenaza
- **Vector de Ataque**: Método usado para atacar
- **Vulnerabilidad**: Debilidad explotada
- **Impacto**: Daño resultante

![Threat Actors por Sofisticación](../0-assets/02-threat-actors.svg)

---

### 2. Tipos de Amenazas

#### Por Origen

```
┌─────────────────────────────────────────────────────────────┐
│                   TIPOS DE AMENAZAS                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌───────────────┐              ┌───────────────┐          │
│  │   EXTERNAS    │              │   INTERNAS    │          │
│  ├───────────────┤              ├───────────────┤          │
│  │ • Hackers     │              │ • Empleados   │          │
│  │ • APTs        │              │ • Contratistas│          │
│  │ • Cibercriminales│           │ • Ex-empleados│          │
│  │ • Hacktivistas│              │ • Partners    │          │
│  └───────────────┘              └───────────────┘          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Por Intención

| Tipo            | Descripción              | Ejemplo                                 |
| --------------- | ------------------------ | --------------------------------------- |
| **Maliciosa**   | Intención de causar daño | Ransomware                              |
| **Accidental**  | Error sin mala intención | Enviar email al destinatario incorrecto |
| **Natural**     | Eventos naturales        | Terremoto que daña data center          |
| **Estructural** | Fallas de sistemas       | Falla de disco duro                     |

---

### 3. Threat Actors (Actores Maliciosos)

#### 3.1 Script Kiddies

```
┌─────────────────────────────────────────────────────────────┐
│  👶 SCRIPT KIDDIES                                          │
├─────────────────────────────────────────────────────────────┤
│  Habilidad:     ⭐☆☆☆☆ (Muy baja)                          │
│  Recursos:      💰☆☆☆☆ (Mínimos)                           │
│  Motivación:    Diversión, ego, curiosidad                  │
│  Herramientas:  Scripts pre-hechos, tutoriales              │
│  Objetivo:      Sitios web fáciles, usuarios comunes        │
├─────────────────────────────────────────────────────────────┤
│  Ejemplo: Adolescente usando herramientas de DDoS gratis    │
└─────────────────────────────────────────────────────────────┘
```

#### 3.2 Hacktivistas

```
┌─────────────────────────────────────────────────────────────┐
│  ✊ HACKTIVISTAS                                             │
├─────────────────────────────────────────────────────────────┤
│  Habilidad:     ⭐⭐⭐☆☆ (Variable)                         │
│  Recursos:      💰💰☆☆☆ (Moderados)                        │
│  Motivación:    Ideología, política, justicia social        │
│  Herramientas:  DDoS, defacement, leaks                     │
│  Objetivo:      Gobiernos, corporaciones "malvadas"         │
├─────────────────────────────────────────────────────────────┤
│  Ejemplo: Anonymous atacando sitios gubernamentales         │
└─────────────────────────────────────────────────────────────┘
```

#### 3.3 Cibercriminales

```
┌─────────────────────────────────────────────────────────────┐
│  💰 CIBERCRIMINALES                                         │
├─────────────────────────────────────────────────────────────┤
│  Habilidad:     ⭐⭐⭐⭐☆ (Alta)                             │
│  Recursos:      💰💰💰💰☆ (Significativos)                 │
│  Motivación:    DINERO 💵                                   │
│  Herramientas:  Ransomware, phishing, malware               │
│  Objetivo:      Cualquiera con dinero o datos valiosos      │
├─────────────────────────────────────────────────────────────┤
│  Ejemplo: Grupos de ransomware como LockBit, ALPHV          │
└─────────────────────────────────────────────────────────────┘
```

**Modelo de Negocio del Cibercrimen:**

```
┌─────────────────────────────────────────────────────────────┐
│              CYBERCRIME-AS-A-SERVICE                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  • Ransomware-as-a-Service (RaaS)                          │
│  • Phishing Kits                                            │
│  • Bulletproof Hosting                                      │
│  • Money Laundering Services                                │
│  • Initial Access Brokers                                   │
│  • Malware-as-a-Service                                     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### 3.4 Insider Threats (Amenazas Internas)

```
┌─────────────────────────────────────────────────────────────┐
│  👤 INSIDER THREATS                                         │
├─────────────────────────────────────────────────────────────┤
│  Habilidad:     Variable                                    │
│  Recursos:      Acceso legítimo (muy peligroso)            │
│  Motivación:    Dinero, venganza, ideología, negligencia    │
│  Herramientas:  Acceso autorizado, conocimiento interno     │
│  Objetivo:      Datos de la organización                    │
├─────────────────────────────────────────────────────────────┤
│  Tipos:                                                     │
│  • Malicioso: Empleado que vende datos                      │
│  • Negligente: Empleado que cae en phishing                 │
│  • Comprometido: Cuenta hackeada de empleado                │
└─────────────────────────────────────────────────────────────┘
```

#### 3.5 APT (Advanced Persistent Threats)

```
┌─────────────────────────────────────────────────────────────┐
│  🏛️ APT - AMENAZAS AVANZADAS PERSISTENTES                  │
├─────────────────────────────────────────────────────────────┤
│  Habilidad:     ⭐⭐⭐⭐⭐ (Elite)                           │
│  Recursos:      💰💰💰💰💰 (Ilimitados - Estados)          │
│  Motivación:    Espionaje, sabotaje, geopolítica            │
│  Herramientas:  Zero-days, malware personalizado            │
│  Objetivo:      Gobiernos, infraestructura crítica          │
├─────────────────────────────────────────────────────────────┤
│  Características:                                           │
│  • Patrocinados por estados-nación                          │
│  • Operaciones a largo plazo (meses/años)                   │
│  • Muy sigilosos y sofisticados                             │
│  • Recursos prácticamente ilimitados                        │
└─────────────────────────────────────────────────────────────┘
```

**APTs Conocidos:**

| Nombre             | País (atribuido) | Objetivos              |
| ------------------ | ---------------- | ---------------------- |
| APT28 (Fancy Bear) | Rusia            | Gobiernos, elecciones  |
| APT29 (Cozy Bear)  | Rusia            | Gobiernos, think tanks |
| APT41              | China            | Espionaje, gaming      |
| Lazarus Group      | Corea del Norte  | Bancos, criptomonedas  |
| APT33              | Irán             | Energía, aviación      |

---

### 4. Vectores de Ataque Comunes

#### Vector: Camino que usa el atacante

```
┌─────────────────────────────────────────────────────────────┐
│              VECTORES DE ATAQUE PRINCIPALES                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📧 EMAIL                                                   │
│     └── Phishing, malware attachments, BEC                  │
│                                                             │
│  🌐 WEB                                                     │
│     └── Drive-by downloads, watering holes, XSS             │
│                                                             │
│  🔌 RED                                                     │
│     └── Scanning, exploits remotos, MitM                    │
│                                                             │
│  💾 REMOVIBLES                                              │
│     └── USB maliciosos, CDs infectados                      │
│                                                             │
│  👤 SOCIAL                                                  │
│     └── Ingeniería social, pretexting, baiting              │
│                                                             │
│  🔗 SUPPLY CHAIN                                            │
│     └── Software comprometido, hardware backdoors           │
│                                                             │
│  ☁️ CLOUD                                                   │
│     └── Misconfiguraciones, APIs inseguras                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Motivaciones de los Atacantes

```
     💰 FINANCIERA        🕵️ ESPIONAJE        ✊ IDEOLÓGICA
          │                    │                    │
          ▼                    ▼                    ▼
    ┌──────────┐         ┌──────────┐         ┌──────────┐
    │Ransomware│         │   APTs   │         │Hacktivism│
    │ Fraude   │         │Competidores│        │ Leaks    │
    │ Robo ID  │         │  Estados │         │  DDoS    │
    └──────────┘         └──────────┘         └──────────┘

     😈 DESTRUCCIÓN       🎮 DIVERSIÓN         😤 VENGANZA
          │                    │                    │
          ▼                    ▼                    ▼
    ┌──────────┐         ┌──────────┐         ┌──────────┐
    │ Sabotaje │         │ Script   │         │ Insiders │
    │ Wiper    │         │ Kiddies  │         │Ex-empleados│
    │Cyberwar  │         │ Trolling │         │          │
    └──────────┘         └──────────┘         └──────────┘
```

---

### 6. Matriz de Threat Actors

| Actor         | Habilidad | Recursos   | Persistencia | Objetivo Principal |
| ------------- | --------- | ---------- | ------------ | ------------------ |
| Script Kiddie | Baja      | Mínimos    | Baja         | Diversión          |
| Hacktivista   | Media     | Bajos      | Media        | Mensaje            |
| Cibercriminal | Alta      | Altos      | Alta         | Dinero             |
| Insider       | Variable  | Acceso     | Variable     | Variable           |
| APT           | Elite     | Ilimitados | Muy Alta     | Espionaje/Sabotaje |

---

### 7. Kill Chain: Anatomía de un Ataque

El **Cyber Kill Chain** (Lockheed Martin) describe las fases de un ataque:

```
┌─────────────────────────────────────────────────────────────┐
│                    CYBER KILL CHAIN                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. RECONNAISSANCE ────► Investigación del objetivo         │
│           │                                                 │
│           ▼                                                 │
│  2. WEAPONIZATION ────► Crear/obtener malware               │
│           │                                                 │
│           ▼                                                 │
│  3. DELIVERY ─────────► Enviar al objetivo (email, web)     │
│           │                                                 │
│           ▼                                                 │
│  4. EXPLOITATION ─────► Explotar vulnerabilidad             │
│           │                                                 │
│           ▼                                                 │
│  5. INSTALLATION ─────► Instalar persistencia               │
│           │                                                 │
│           ▼                                                 │
│  6. COMMAND & CONTROL ► Establecer comunicación             │
│           │                                                 │
│           ▼                                                 │
│  7. ACTIONS ON OBJECTIVES ► Lograr el objetivo              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

![Cyber Kill Chain](../0-assets/03-cyber-kill-chain.svg)

---

### 8. Tendencias Actuales en Amenazas

#### 2024-2026 Landscape

```
┌─────────────────────────────────────────────────────────────┐
│              TENDENCIAS DE AMENAZAS                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🤖 AI-Powered Attacks                                      │
│     • Phishing más convincente con LLMs                     │
│     • Deepfakes para fraude                                 │
│     • Evasión de detección automatizada                     │
│                                                             │
│  🔗 Supply Chain Attacks                                    │
│     • Comprometer un proveedor = acceso a miles             │
│     • Software dependencies maliciosas                      │
│                                                             │
│  💸 Ransomware Evolution                                    │
│     • Double/Triple extorsión                               │
│     • Ransomware-as-a-Service maduro                        │
│     • Ataques a infraestructura crítica                     │
│                                                             │
│  ☁️ Cloud Security Challenges                               │
│     • Misconfiguraciones                                    │
│     • Identity attacks                                      │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🧪 Ejercicio Mental

Clasifica cada escenario por tipo de threat actor más probable:

1. Ataque DDoS después de controversia política de una empresa
2. Robo de propiedad intelectual de empresa tech durante meses
3. Ransomware enviado a 10,000 empresas pequeñas
4. Empleado descargando datos antes de renunciar
5. Defacement de sitio web con mensaje "pwned by h4x0r"

<details>
<summary>Ver respuestas</summary>

1. **Hacktivista** - Motivación ideológica, respuesta a evento público
2. **APT** - Persistencia larga, objetivo específico, espionaje
3. **Cibercriminal** - Motivación financiera, ataques masivos
4. **Insider Threat** - Empleado con acceso legítimo
5. **Script Kiddie** - Ataque simple, mensaje inmaduro

</details>

---

## ✅ Checklist de Comprensión

- [ ] Puedo definir qué es una amenaza y sus componentes
- [ ] Identifico los principales tipos de threat actors
- [ ] Entiendo las motivaciones de cada tipo de atacante
- [ ] Conozco los vectores de ataque más comunes
- [ ] Comprendo el concepto de Kill Chain

---

## 📚 Recursos Adicionales

- [MITRE ATT&CK Framework](https://attack.mitre.org/)
- [Verizon DBIR](https://www.verizon.com/business/resources/reports/dbir/) - Data Breach Investigation Report
- [Mandiant Threat Intelligence](https://www.mandiant.com/resources/reports)

---

## 🔗 Navegación

|          ⬅️ Anterior           |               Siguiente ➡️               |
| :----------------------------: | :--------------------------------------: |
| [Triada CIA](02-triada-cia.md) | [Threat Modeling](04-threat-modeling.md) |
