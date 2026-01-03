# 🎯 Threat Modeling (Modelado de Amenazas)

## 🎯 Objetivos

- Comprender qué es el threat modeling y por qué es importante
- Aprender el framework STRIDE para identificar amenazas
- Aplicar threat modeling a escenarios reales
- Evaluar riesgos usando probabilidad e impacto

---

## 📋 Contenido

### 1. ¿Qué es Threat Modeling?

> **Threat Modeling** es un proceso estructurado para identificar, priorizar y abordar amenazas potenciales a un sistema, aplicación o proceso.

#### Las Cuatro Preguntas del Threat Modeling

```
┌─────────────────────────────────────────────────────────────┐
│              PREGUNTAS FUNDAMENTALES                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. ¿Qué estamos construyendo/protegiendo?                 │
│     └── Alcance y activos                                   │
│                                                             │
│  2. ¿Qué puede salir mal?                                  │
│     └── Identificar amenazas                                │
│                                                             │
│  3. ¿Qué vamos a hacer al respecto?                        │
│     └── Mitigaciones y controles                            │
│                                                             │
│  4. ¿Hicimos un buen trabajo?                              │
│     └── Validación y mejora continua                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. ¿Por qué hacer Threat Modeling?

#### Beneficios

| Beneficio        | Descripción                                 |
| ---------------- | ------------------------------------------- |
| **Proactividad** | Encontrar problemas antes que los atacantes |
| **Priorización** | Enfocar recursos en amenazas reales         |
| **Comunicación** | Lenguaje común entre equipos                |

![STRIDE Framework](../0-assets/04-stride-framework.svg)

![Matriz de Riesgos](../0-assets/05-risk-matrix.svg)
| **Documentación** | Registro de decisiones de seguridad |
| **Ahorro** | Más barato arreglar en diseño que en producción |

#### El Costo de No Hacerlo

```
         Costo de arreglar un bug de seguridad

         $30,000 ┤                              ╭────
                 │                         ╭────╯
         $15,000 ┤                    ╭────╯
                 │               ╭────╯
          $5,000 ┤          ╭────╯
                 │     ╭────╯
          $1,000 ┤╭────╯
                 │
                 └────┬────┬────┬────┬────┬────┬────►
                    Diseño  Dev  Test  QA  Prod  Post
```

---

### 3. Framework STRIDE

**STRIDE** es un framework desarrollado por Microsoft para categorizar amenazas:

```
┌─────────────────────────────────────────────────────────────┐
│                        STRIDE                               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  S - SPOOFING          (Suplantación de identidad)         │
│      └── Pretender ser alguien/algo más                     │
│      └── CIA: Autenticación                                 │
│                                                             │
│  T - TAMPERING         (Manipulación)                       │
│      └── Modificar datos o código                           │
│      └── CIA: INTEGRIDAD                                    │
│                                                             │
│  R - REPUDIATION       (Repudio)                            │
│      └── Negar haber realizado una acción                   │
│      └── CIA: No repudio                                    │
│                                                             │
│  I - INFORMATION DISCLOSURE  (Divulgación)                  │
│      └── Acceso no autorizado a información                 │
│      └── CIA: CONFIDENCIALIDAD                              │
│                                                             │
│  D - DENIAL OF SERVICE (Denegación de servicio)             │
│      └── Hacer que un servicio no esté disponible           │
│      └── CIA: DISPONIBILIDAD                                │
│                                                             │
│  E - ELEVATION OF PRIVILEGE (Elevación de privilegios)      │
│      └── Obtener permisos no autorizados                    │
│      └── CIA: Autorización                                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### STRIDE en Detalle

| Categoría           | Pregunta                        | Ejemplo              | Mitigación         |
| ------------------- | ------------------------------- | -------------------- | ------------------ |
| **Spoofing**        | ¿Pueden hacerse pasar por otro? | Robo de credenciales | MFA, certificados  |
| **Tampering**       | ¿Pueden modificar datos?        | SQL injection        | Validación, firmas |
| **Repudiation**     | ¿Pueden negar acciones?         | Borrar logs          | Logs inmutables    |
| **Info Disclosure** | ¿Pueden ver datos privados?     | Data breach          | Cifrado, ACLs      |
| **DoS**             | ¿Pueden tumbar el servicio?     | DDoS                 | Rate limiting, CDN |
| **Elevation**       | ¿Pueden escalar privilegios?    | Privilege escalation | Least privilege    |

---

### 4. Proceso de Threat Modeling

#### Paso 1: Definir el Alcance

Crear un **diagrama del sistema** que incluya:

```
┌─────────────────────────────────────────────────────────────┐
│                  DIAGRAMA DE FLUJO DE DATOS                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐         ┌──────────┐         ┌──────────┐    │
│  │          │  HTTPS  │          │  SQL    │          │    │
│  │  Usuario │────────►│  Web App │────────►│    DB    │    │
│  │          │         │          │         │          │    │
│  └──────────┘         └──────────┘         └──────────┘    │
│       │                    │                    │           │
│       │                    │                    │           │
│       ▼                    ▼                    ▼           │
│  [TRUST BOUNDARY 1]   [TRUST BOUNDARY 2]   [DATA STORE]    │
│                                                             │
│  Leyenda:                                                   │
│  ─────── = Flujo de datos                                   │
│  [     ] = Trust boundary (límite de confianza)             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Elementos a incluir:**

- Actores externos (usuarios, sistemas)
- Procesos (aplicaciones, servicios)
- Data stores (bases de datos, archivos)
- Flujos de datos (flechas con protocolo)
- Trust boundaries (límites donde cambia el nivel de confianza)

#### Paso 2: Identificar Amenazas con STRIDE

Para cada componente y flujo, aplicar STRIDE:

```
┌─────────────────────────────────────────────────────────────┐
│        ANÁLISIS STRIDE: Login de Usuario                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Flujo: Usuario → Web App (credenciales)                    │
│                                                             │
│  S - ¿Pueden suplantar al usuario?                         │
│      ⚠️ Sí: Robo de credenciales via phishing               │
│                                                             │
│  T - ¿Pueden modificar la petición?                        │
│      ⚠️ Sí: MitM si no hay HTTPS                            │
│                                                             │
│  R - ¿Pueden negar el login?                               │
│      ⚠️ Sí: Sin logs de autenticación                       │
│                                                             │
│  I - ¿Pueden ver las credenciales?                         │
│      ⚠️ Sí: Tráfico sin cifrar                              │
│                                                             │
│  D - ¿Pueden impedir el login?                             │
│      ⚠️ Sí: Brute force bloqueando cuenta                   │
│                                                             │
│  E - ¿Pueden obtener más privilegios?                      │
│      ⚠️ Sí: Bypass de autenticación                         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Paso 3: Evaluar Riesgos

**Riesgo = Probabilidad × Impacto**

##### Matriz de Riesgos

```
         IMPACTO
         Alto    │  MEDIO  │  ALTO   │ CRÍTICO │
                 ├─────────┼─────────┼─────────┤
         Medio   │  BAJO   │  MEDIO  │  ALTO   │
                 ├─────────┼─────────┼─────────┤
         Bajo    │  BAJO   │  BAJO   │  MEDIO  │
                 └─────────┴─────────┴─────────┘
                    Baja     Media     Alta
                        PROBABILIDAD
```

##### Escala de Probabilidad

| Nivel     | Descripción  | Criterio                                           |
| --------- | ------------ | -------------------------------------------------- |
| **Alta**  | Muy probable | Exploit público disponible, atacantes activos      |
| **Media** | Posible      | Requiere habilidad moderada                        |
| **Baja**  | Improbable   | Requiere habilidades avanzadas y acceso específico |

##### Escala de Impacto

| Nivel     | Descripción   | Criterio                                       |
| --------- | ------------- | ---------------------------------------------- |
| **Alto**  | Crítico       | Pérdida de datos masiva, daño financiero mayor |
| **Medio** | Significativo | Afecta operaciones, pérdida parcial            |
| **Bajo**  | Menor         | Inconveniente, sin pérdida de datos            |

#### Paso 4: Definir Mitigaciones

Para cada amenaza identificada, definir controles:

```
┌─────────────────────────────────────────────────────────────┐
│              AMENAZA → MITIGACIÓN                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Amenaza: Suplantación de usuario (Spoofing)               │
│  Riesgo: ALTO                                               │
│                                                             │
│  Mitigaciones:                                              │
│  ┌────────────────────────────────────────────────────────┐│
│  │ 1. Implementar MFA                          [CRÍTICO]  ││
│  │ 2. Política de contraseñas fuertes          [ALTO]     ││
│  │ 3. Monitoreo de logins anómalos             [MEDIO]    ││
│  │ 4. Educación sobre phishing                 [MEDIO]    ││
│  └────────────────────────────────────────────────────────┘│
│                                                             │
│  Estado: ✅ MFA implementado, ⏳ Monitoreo pendiente        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Threat Model para Vida Personal

Aplicar threat modeling no es solo para empresas. Tu "vida digital" también tiene activos que proteger:

#### Activos Personales

```
┌─────────────────────────────────────────────────────────────┐
│              ACTIVOS DIGITALES PERSONALES                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  💳 FINANCIEROS                                             │
│     • Cuentas bancarias                                     │
│     • Tarjetas de crédito                                   │
│     • Criptomonedas                                         │
│     • Apps de pago (PayPal, Venmo)                         │
│                                                             │
│  🔐 IDENTIDAD                                               │
│     • Cuentas de email                                      │
│     • Redes sociales                                        │
│     • Documentos de identidad digitales                     │
│     • Historial médico                                      │
│                                                             │
│  💾 DATOS                                                   │
│     • Fotos y videos personales                             │
│     • Documentos importantes                                │
│     • Conversaciones privadas                               │
│     • Contraseñas                                           │
│                                                             │
│  📱 DISPOSITIVOS                                            │
│     • Smartphone                                            │
│     • Laptop/PC                                             │
│     • Tablets                                               │
│     • Smart devices (IoT)                                   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Threat Model Personal - Ejemplo

```
┌─────────────────────────────────────────────────────────────┐
│           THREAT MODEL: EMAIL PERSONAL                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ACTIVO: Cuenta de Gmail principal                          │
│  VALOR: CRÍTICO (conectada a todo)                          │
│                                                             │
│  AMENAZAS (STRIDE):                                         │
│                                                             │
│  S - Spoofing: Phishing para robar credenciales            │
│      Riesgo: ALTO                                           │
│      → Mitigación: MFA activado ✅                          │
│                                                             │
│  T - Tampering: Modificar emails en tránsito               │
│      Riesgo: BAJO (Gmail usa TLS)                          │
│      → Mitigación: Verificar HTTPS ✅                       │
│                                                             │
│  R - Repudiation: Negar envío de emails                    │
│      Riesgo: BAJO                                           │
│      → Mitigación: Gmail mantiene logs ✅                   │
│                                                             │
│  I - Info Disclosure: Acceso no autorizado a emails        │
│      Riesgo: ALTO                                           │
│      → Mitigación: MFA + revisión de sesiones activas      │
│                                                             │
│  D - DoS: Bloqueo de cuenta                                │
│      Riesgo: MEDIO                                          │
│      → Mitigación: Recovery options configurados ⚠️         │
│                                                             │
│  E - Elevation: Acceso a otras cuentas desde email         │
│      Riesgo: CRÍTICO                                        │
│      → Mitigación: No reusar passwords ⚠️ PENDIENTE        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

### 6. Otras Metodologías

#### DREAD (Obsoleto pero útil para entender)

| Letra | Significado     | Pregunta                      |
| ----- | --------------- | ----------------------------- |
| **D** | Damage          | ¿Cuánto daño causaría?        |
| **R** | Reproducibility | ¿Qué tan fácil es reproducir? |
| **E** | Exploitability  | ¿Qué tan fácil es explotar?   |
| **A** | Affected users  | ¿Cuántos usuarios afectados?  |
| **D** | Discoverability | ¿Qué tan fácil es descubrir?  |

#### PASTA (Process for Attack Simulation and Threat Analysis)

7 etapas enfocadas en riesgo de negocio:

1. Define objectives
2. Define technical scope
3. Application decomposition
4. Threat analysis
5. Vulnerability analysis
6. Attack modeling
7. Risk/impact analysis

#### OCTAVE (Operationally Critical Threat, Asset, and Vulnerability Evaluation)

Enfoque organizacional, 3 fases:

1. Build asset-based threat profiles
2. Identify infrastructure vulnerabilities
3. Develop security strategy

---

### 7. Plantilla de Threat Model

```
┌─────────────────────────────────────────────────────────────┐
│                 THREAT MODEL TEMPLATE                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  SISTEMA: _____________________________________________     │
│  FECHA: _______________  AUTOR: ____________________       │
│                                                             │
│  ═══════════════════════════════════════════════════════   │
│                                                             │
│  1. ALCANCE Y ACTIVOS                                       │
│     • Descripción del sistema:                              │
│     • Activos a proteger:                                   │
│     • Trust boundaries:                                     │
│                                                             │
│  2. DIAGRAMA                                                │
│     [Insertar diagrama de flujo de datos]                   │
│                                                             │
│  3. AMENAZAS IDENTIFICADAS                                  │
│     ┌────────┬────────────┬────────┬───────────────────┐   │
│     │ ID     │ Categoría  │ Riesgo │ Descripción       │   │
│     ├────────┼────────────┼────────┼───────────────────┤   │
│     │ T-001  │ Spoofing   │ Alto   │                   │   │
│     │ T-002  │ Tampering  │ Medio  │                   │   │
│     └────────┴────────────┴────────┴───────────────────┘   │
│                                                             │
│  4. MITIGACIONES                                            │
│     ┌────────┬───────────────────┬──────────┬──────────┐   │
│     │ Threat │ Mitigación        │ Estado   │ Owner    │   │
│     ├────────┼───────────────────┼──────────┼──────────┤   │
│     │ T-001  │ Implementar MFA   │ Pendiente│          │   │
│     └────────┴───────────────────┴──────────┴──────────┘   │
│                                                             │
│  5. RIESGOS RESIDUALES                                      │
│     • Riesgos aceptados:                                    │
│     • Justificación:                                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ✅ Checklist de Comprensión

- [ ] Puedo explicar qué es threat modeling y sus beneficios
- [ ] Conozco las cuatro preguntas fundamentales
- [ ] Entiendo y puedo aplicar STRIDE
- [ ] Sé crear una matriz de riesgos
- [ ] Puedo aplicar threat modeling a mi vida personal

---

## 📚 Recursos Adicionales

- [Microsoft Threat Modeling Tool](https://aka.ms/threatmodelingtool)
- [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
- [Threat Modeling: Designing for Security](https://shostack.org/books/threat-modeling-book) - Adam Shostack

---

## 🔗 Navegación

|                 ⬅️ Anterior                  |                       Siguiente ➡️                       |
| :------------------------------------------: | :------------------------------------------------------: |
| [Amenazas y Actores](03-amenazas-actores.md) | [Ejercicio 01](../2-ejercicios/01-identificar-amenazas/) |
