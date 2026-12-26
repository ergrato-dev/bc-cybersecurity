# 🎯 Proyecto Semana 01: Análisis de Seguridad Personal

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 📋 Descripción

En este proyecto integrador aplicarás todos los conceptos aprendidos durante la semana para realizar un **análisis completo de tu postura de seguridad personal** y crear un plan de mejora accionable.

---

## 🎯 Objetivos

- Aplicar la triada CIA a tu contexto personal
- Realizar threat modeling de tu vida digital
- Evaluar tu postura de seguridad actual
- Crear un plan de acción priorizado

---

## ⏱️ Tiempo Estimado

1.5 - 2 horas

---

## 📝 Entregable

Un documento profesional que incluya:

1. **Resumen Ejecutivo** (1 página)
2. **Inventario de Activos** (detallado)
3. **Threat Model Completo**
4. **Evaluación de Postura Actual**
5. **Plan de Acción** (priorizado con timeline)

---

## 📖 Instrucciones Detalladas

### Parte 1: Resumen Ejecutivo

Escribe un resumen de 1 página que incluya:

- Tu nivel de exposición digital (bajo/medio/alto)
- Los 3 principales riesgos identificados
- Estado general de tu seguridad (1-10)
- Hallazgos más importantes

---

### Parte 2: Inventario Completo de Activos

Documenta TODOS tus activos digitales organizados por categoría:

#### 2.1 Dispositivos

```markdown
| Dispositivo | Modelo | SO  | Cifrado | PIN/Biométrico | Antivirus | Última Actualización |
| ----------- | ------ | --- | ------- | -------------- | --------- | -------------------- |
|             |        |     | Sí/No   | Sí/No          | Sí/No     |                      |
```

#### 2.2 Cuentas (mínimo 10)

```markdown
| Cuenta | Tipo                      | Email asociado | MFA   | Password Manager | Última vez cambiada |
| ------ | ------------------------- | -------------- | ----- | ---------------- | ------------------- |
|        | Email/Social/Finanzas/... |                | Sí/No | Sí/No            |                     |
```

#### 2.3 Datos Sensibles

```markdown
| Dato | Ubicación        | Backup | Cifrado | Impacto si se compromete |
| ---- | ---------------- | ------ | ------- | ------------------------ |
|      | Local/Nube/Ambos | Sí/No  | Sí/No   |                          |
```

#### 2.4 Servicios y Suscripciones

```markdown
| Servicio | Datos almacenados | Método de pago guardado | Nivel de riesgo |
| -------- | ----------------- | ----------------------- | --------------- |
|          |                   | Sí/No                   | Bajo/Medio/Alto |
```

---

### Parte 3: Threat Model Completo

#### 3.1 Diagrama de Ecosistema

Crea un diagrama que muestre:

- Todos tus dispositivos
- Cómo se conectan entre sí
- Servicios en la nube que usas
- Trust boundaries

#### 3.2 Análisis STRIDE

Aplica STRIDE a tu ecosistema completo:

```markdown
| Categoría       | Amenaza Específica | Activo Afectado | Probabilidad | Impacto | Riesgo |
| --------------- | ------------------ | --------------- | ------------ | ------- | ------ |
| Spoofing        |                    |                 | B/M/A        | B/M/A   |        |
| Tampering       |                    |                 |              |         |        |
| Repudiation     |                    |                 |              |         |        |
| Info Disclosure |                    |                 |              |         |        |
| DoS             |                    |                 |              |         |        |
| Elevation       |                    |                 |              |         |        |
```

#### 3.3 Matriz de Riesgos Visual

Ubica tus amenazas en la matriz y clasifica:

- 🔴 **Crítico**: Acción inmediata
- 🟠 **Alto**: Acción esta semana
- 🟡 **Medio**: Acción este mes
- 🟢 **Bajo**: Monitorear

---

### Parte 4: Evaluación de Postura Actual

Evalúa tu estado actual en cada área (1-10):

```markdown
| Área                   | Puntuación | Justificación |
| ---------------------- | ---------- | ------------- |
| Gestión de Contraseñas | /10        |               |
| Autenticación (MFA)    | /10        |               |
| Cifrado de Datos       | /10        |               |
| Backups                | /10        |               |
| Actualizaciones        | /10        |               |
| Conciencia de Phishing | /10        |               |
| Seguridad de Red       | /10        |               |
| Privacidad             | /10        |               |
| **PROMEDIO**           | /10        |               |
```

#### Hallazgos Críticos

Lista los problemas más graves encontrados:

1. **Crítico #1:** **\_\_\_**
2. **Crítico #2:** **\_\_\_**
3. **Crítico #3:** **\_\_\_**

#### Puntos Fuertes

Lista lo que ya haces bien:

1. **Fortaleza #1:** **\_\_\_**
2. **Fortaleza #2:** **\_\_\_**
3. **Fortaleza #3:** **\_\_\_**

---

### Parte 5: Plan de Acción

Crea un plan de mejora estructurado:

#### 5.1 Acciones Inmediatas (Esta Semana)

```markdown
| #   | Acción | Riesgo que mitiga | Tiempo estimado | Costo |
| --- | ------ | ----------------- | --------------- | ----- |
| 1   |        |                   |                 |       |
| 2   |        |                   |                 |       |
| 3   |        |                   |                 |       |
```

#### 5.2 Acciones a Corto Plazo (Este Mes)

```markdown
| #   | Acción | Riesgo que mitiga | Tiempo estimado | Costo |
| --- | ------ | ----------------- | --------------- | ----- |
| 1   |        |                   |                 |       |
| 2   |        |                   |                 |       |
| 3   |        |                   |                 |       |
```

#### 5.3 Acciones a Mediano Plazo (3 Meses)

```markdown
| #   | Acción | Riesgo que mitiga | Tiempo estimado | Costo |
| --- | ------ | ----------------- | --------------- | ----- |
| 1   |        |                   |                 |       |
| 2   |        |                   |                 |       |
| 3   |        |                   |                 |       |
```

#### 5.4 Hábitos a Desarrollar

Lista hábitos de seguridad que adoptarás:

1. ***
2. ***
3. ***

---

## 📊 Rúbrica de Evaluación

| Sección               | Puntos  | Criterios                                     |
| --------------------- | ------- | --------------------------------------------- |
| Resumen Ejecutivo     | 10      | Claro, conciso, identifica puntos clave       |
| Inventario de Activos | 20      | Completo, bien categorizado                   |
| Threat Model          | 25      | STRIDE aplicado correctamente, diagrama claro |
| Evaluación de Postura | 15      | Honesta, justificada                          |
| Plan de Acción        | 20      | Realista, priorizado, con timeline            |
| Presentación          | 10      | Profesional, bien estructurado                |
| **Total**             | **100** |                                               |

---

## 📁 Estructura del Entregable

```
week-01-apellido-nombre-proyecto/
├── README.md              # Documento principal
├── assets/
│   └── diagrama-ecosistema.png (o .svg)
└── anexos/
    └── (documentos adicionales si los hay)
```

---

## 💡 Tips para un Buen Proyecto

1. **Sé exhaustivo** en el inventario - no olvides dispositivos IoT, smart TVs, etc.
2. **Sé honesto** en la evaluación - el objetivo es mejorar, no aparentar
3. **Sé realista** en el plan - mejor pocas acciones que harás que muchas que no
4. **Piensa en dependencias** - ¿qué pasa si pierdes acceso a tu email principal?
5. **Documenta el "por qué"** - justifica tus evaluaciones y prioridades

---

## ⚠️ Nota de Privacidad

- No incluyas contraseñas reales
- Usa nombres genéricos si prefieres ("banco principal" vs nombre del banco)
- El documento debe ser profesional pero no necesita exponer información sensible

---

## 🔗 Recursos de Apoyo

- [Have I Been Pwned](https://haveibeenpwned.com/) - Verificar si tus datos han sido filtrados
- [Password Checkup](https://passwords.google.com/checkup) - Verificar seguridad de contraseñas
- [Security Planner (EFF)](https://securityplanner.org/) - Recomendaciones personalizadas

---

## ✅ Checklist de Entrega

- [ ] Documento completo con las 5 partes
- [ ] Diagrama de ecosistema incluido
- [ ] Mínimo 10 cuentas analizadas
- [ ] STRIDE aplicado correctamente
- [ ] Plan de acción con fechas
- [ ] Formato profesional
- [ ] Nomenclatura correcta del archivo

---

## 📅 Fecha de Entrega

**Día 7 de la Semana 01**

---

## 🔗 Navegación

|                        ⬅️ Anterior                        |            Inicio             |
| :-------------------------------------------------------: | :---------------------------: |
| [Ejercicio 02](../2-ejercicios/02-threat-model-personal/) | [README Semana](../README.md) |
