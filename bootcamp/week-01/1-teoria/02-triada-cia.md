# 🔺 La Triada CIA

## 🎯 Objetivos

- Comprender los tres pilares fundamentales de la seguridad de la información
- Identificar cómo aplicar CIA en escenarios reales
- Reconocer amenazas que afectan cada pilar
- Aplicar el concepto para evaluar controles de seguridad

---

## 📋 Contenido

### 1. ¿Qué es la Triada CIA?

La **Triada CIA** es el modelo fundamental de la seguridad de la información. Representa los tres objetivos principales que toda estrategia de seguridad debe proteger:

```
                    ┌─────────────────────┐
                    │  CONFIDENTIALITY    │
                    │  (Confidencialidad) │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                                 │
              ▼                                 ▼
┌─────────────────────┐             ┌─────────────────────┐
│     INTEGRITY       │             │   AVAILABILITY      │
│    (Integridad)     │◄───────────►│  (Disponibilidad)   │
└─────────────────────┘             └─────────────────────┘
```

![Diagrama Triada CIA](../0-assets/01-triada-cia.svg)

> **Nota**: "CIA" viene del inglés: **C**onfidentiality, **I**ntegrity, **A**vailability

---

### 2. Confidencialidad (Confidentiality)

#### Definición

> La información solo es accesible para quienes están **autorizados** a verla.

#### Objetivo

Prevenir la divulgación no autorizada de información sensible.

#### Ejemplos de Confidencialidad

| ✅ Buena práctica                 | ❌ Violación                              |
| --------------------------------- | ----------------------------------------- |
| Cifrar emails sensibles           | Email con datos confidenciales sin cifrar |
| Contraseñas hasheadas en BD       | Contraseñas en texto plano                |
| Control de acceso basado en roles | Todos tienen acceso admin                 |
| Cifrado de disco completo         | Laptop robada sin cifrado                 |

#### Amenazas a la Confidencialidad

```
┌─────────────────────────────────────────────────────────────┐
│                AMENAZAS A CONFIDENCIALIDAD                  │
├─────────────────────────────────────────────────────────────┤
│  🎣 Phishing           - Robo de credenciales               │
│  🔓 Acceso no autorizado - Bypass de autenticación          │
│  📡 Interceptación     - Man-in-the-middle                  │
│  💻 Malware            - Spyware, keyloggers                │
│  👤 Insider threats    - Empleados maliciosos               │
│  📸 Shoulder surfing   - Observación física                 │
│  🗑️ Dumpster diving    - Búsqueda en basura                 │
└─────────────────────────────────────────────────────────────┘
```

#### Controles para Confidencialidad

1. **Cifrado** (Encryption)

   - En tránsito: TLS/SSL, VPN
   - En reposo: AES, cifrado de disco

2. **Control de Acceso**

   - Autenticación fuerte (MFA)
   - Autorización basada en roles (RBAC)

3. **Clasificación de Datos**

   - Público, Interno, Confidencial, Restringido

4. **Protección Física**
   - Cerraduras, cámaras, guardias

---

### 3. Integridad (Integrity)

#### Definición

> La información es **precisa**, **completa** y no ha sido **alterada** de forma no autorizada.

#### Objetivo

Asegurar que los datos no sean modificados de manera inesperada o maliciosa.

#### Ejemplos de Integridad

| ✅ Buena práctica              | ❌ Violación                    |
| ------------------------------ | ------------------------------- |
| Checksums para descargas       | Malware inyectado en software   |
| Firmas digitales en documentos | Contrato alterado sin detección |
| Control de versiones (Git)     | Cambios sin auditoría           |
| Logs inmutables                | Logs modificados por atacante   |

#### Amenazas a la Integridad

```
┌─────────────────────────────────────────────────────────────┐
│                  AMENAZAS A INTEGRIDAD                      │
├─────────────────────────────────────────────────────────────┤
│  💉 SQL Injection      - Modificación de base de datos      │
│  🦠 Malware            - Corrupción de archivos             │
│  👤 Insider threats    - Manipulación de datos              │
│  🔄 MITM               - Alteración en tránsito             │
│  ⚡ Errores de sistema - Corrupción accidental              │
│  🎭 Spoofing           - Suplantación de origen             │
└─────────────────────────────────────────────────────────────┘
```

#### Controles para Integridad

1. **Hashing**

   - MD5 (obsoleto), SHA-256, SHA-3
   - Verificar que datos no cambiaron

2. **Firmas Digitales**

   - Autenticidad + integridad
   - Código firmado, documentos

3. **Control de Versiones**

   - Git, backups versionados
   - Auditoría de cambios

4. **Validación de Input**
   - Sanitización de datos
   - Prevención de inyecciones

---

### 4. Disponibilidad (Availability)

#### Definición

> La información y sistemas están **accesibles** cuando los usuarios autorizados los necesitan.

#### Objetivo

Asegurar que servicios y datos estén disponibles de forma confiable.

#### Ejemplos de Disponibilidad

| ✅ Buena práctica      | ❌ Violación              |
| ---------------------- | ------------------------- |
| Servidores redundantes | Single point of failure   |
| Backups regulares      | Ransomware sin backup     |
| CDN para distribución  | DDoS exitoso              |
| UPS y generadores      | Corte de luz sin respaldo |

#### Amenazas a la Disponibilidad

```
┌─────────────────────────────────────────────────────────────┐
│                AMENAZAS A DISPONIBILIDAD                    │
├─────────────────────────────────────────────────────────────┤
│  🌊 DDoS               - Inundación de tráfico              │
│  🔒 Ransomware         - Cifrado malicioso de datos         │
│  ⚡ Fallas de hardware - Discos, servidores                 │
│  🔥 Desastres naturales- Incendios, inundaciones            │
│  🐛 Bugs de software   - Crashes, memory leaks              │
│  👷 Errores humanos    - Configuraciones incorrectas        │
│  🔌 Fallas de energía  - Cortes eléctricos                  │
└─────────────────────────────────────────────────────────────┘
```

#### Controles para Disponibilidad

1. **Redundancia**

   - Servidores múltiples
   - RAID para discos
   - Múltiples ISPs

2. **Backups**

   - Regla 3-2-1
   - Backups offline

3. **Disaster Recovery**

   - Sitios alternativos
   - Planes de continuidad (BCP)

4. **Monitoreo**
   - Alertas de disponibilidad
   - Auto-scaling

---

### 5. Balance de la Triada

> ⚖️ **Los tres pilares deben estar balanceados**. Enfocarse demasiado en uno puede comprometer los otros.

#### Ejemplos de Desequilibrio

| Escenario                             | Problema                             |
| ------------------------------------- | ------------------------------------ |
| Sistema ultra-cifrado, pero lento     | Confidencialidad ↑, Disponibilidad ↓ |
| Acceso abierto para "productividad"   | Disponibilidad ↑, Confidencialidad ↓ |
| Tantos backups que dificultan auditar | Disponibilidad ↑, Integridad ↓       |

#### El Arte del Balance

```
     Máxima Seguridad                    Máxima Usabilidad
          ◄─────────────────────────────────────►
                         │
                    ⚖️ Balance

 "La seguridad perfecta es enemiga de la seguridad práctica"
```

---

### 6. CIA Extendida: Otros Principios

Algunos frameworks extienden la triada con principios adicionales:

| Principio          | Descripción                             |
| ------------------ | --------------------------------------- |
| **Autenticación**  | Verificar identidad del usuario         |
| **No repudio**     | No poder negar una acción realizada     |
| **Accountability** | Responsabilidad y auditoría de acciones |

---

### 7. Aplicación Práctica

#### Caso de Estudio: Sistema Bancario

```
┌─────────────────────────────────────────────────────────────┐
│                    BANCO ONLINE                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  CONFIDENCIALIDAD:                                          │
│  • Cifrado TLS para conexiones                              │
│  • Datos de tarjetas cifrados (PCI-DSS)                     │
│  • Autenticación MFA obligatoria                            │
│                                                             │
│  INTEGRIDAD:                                                │
│  • Firmas digitales en transferencias                       │
│  • Checksums en comunicaciones                              │
│  • Logs inmutables de transacciones                         │
│                                                             │
│  DISPONIBILIDAD:                                            │
│  • Data centers redundantes                                 │
│  • 99.99% uptime SLA                                        │
│  • Protección anti-DDoS                                     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🧪 Ejercicio Mental

Para cada escenario, identifica qué pilar de CIA está principalmente comprometido:

1. Un hacker roba la base de datos de contraseñas
2. Un empleado modifica registros financieros sin autorización
3. Un ataque DDoS tumba el sitio web por 3 horas
4. Un email interno se filtra a la prensa
5. Un virus corrompe archivos de configuración
6. El servidor de backups falla durante un desastre

<details>
<summary>Ver respuestas</summary>

1. **Confidencialidad** - Acceso no autorizado a datos
2. **Integridad** - Modificación no autorizada
3. **Disponibilidad** - Servicio no accesible
4. **Confidencialidad** - Divulgación no autorizada
5. **Integridad** - Datos corrompidos
6. **Disponibilidad** - Recurso no disponible

</details>

---

## ✅ Checklist de Comprensión

- [ ] Puedo explicar cada pilar de la triada CIA
- [ ] Identifico amenazas para cada pilar
- [ ] Conozco controles para proteger cada pilar
- [ ] Entiendo la importancia del balance
- [ ] Puedo aplicar CIA a escenarios reales

---

## 📚 Recursos Adicionales

- [NIST - Information Security](https://www.nist.gov/topics/information-security)
- [CS50 Cybersecurity - CIA Triad](https://cs50.harvard.edu/cybersecurity/)

---

## 🔗 Navegación

|                ⬅️ Anterior                 |                 Siguiente ➡️                 |
| :----------------------------------------: | :------------------------------------------: |
| [Introducción](01-intro-ciberseguridad.md) | [Amenazas y Actores](03-amenazas-actores.md) |
