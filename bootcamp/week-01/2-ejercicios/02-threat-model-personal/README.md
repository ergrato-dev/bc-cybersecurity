# 🛡️ Ejercicio 02: Threat Model Personal

## 🎯 Objetivo

Aplicar el framework STRIDE para crear un modelo de amenazas de tu propia vida digital, identificando activos, amenazas y mitigaciones.

---

## ⏱️ Tiempo Estimado

120 minutos

---

## 📋 Instrucciones

En este ejercicio crearás un threat model completo de tu vida digital personal. Seguirás los pasos del proceso de threat modeling aprendido en la teoría.

---

## Paso 1: Inventario de Activos Digitales (30 min)

Completa el siguiente inventario de tus activos digitales:

### 1.1 Dispositivos

| Dispositivo   | Descripción        | Datos Sensibles              | Nivel de Protección Actual |
| ------------- | ------------------ | ---------------------------- | -------------------------- |
| Ej: iPhone 14 | Teléfono principal | Fotos, apps bancarias, email | PIN + Face ID              |
|               |                    |                              |                            |
|               |                    |                              |                            |
|               |                    |                              |                            |

### 1.2 Cuentas Online

| Cuenta             | Importancia (1-5) | ¿Tiene MFA? | ¿Contraseña única? | Conectada a...        |
| ------------------ | ----------------- | ----------- | ------------------ | --------------------- |
| Ej: Gmail personal | 5                 | Sí          | Sí                 | Banco, redes sociales |
|                    |                   |             |                    |                       |
|                    |                   |             |                    |                       |
|                    |                   |             |                    |                       |
|                    |                   |             |                    |                       |

### 1.3 Datos Valiosos

| Tipo de Dato         | Dónde está almacenado  | ¿Tiene backup? | Impacto si se pierde/roba |
| -------------------- | ---------------------- | -------------- | ------------------------- |
| Ej: Fotos familiares | iCloud + disco externo | Sí             | Alto (irreemplazables)    |
|                      |                        |                |                           |
|                      |                        |                |                           |
|                      |                        |                |                           |

---

## Paso 2: Diagrama de tu Ecosistema Digital (20 min)

Dibuja (o describe) cómo están conectados tus activos:

```
Ejemplo:

                    ┌─────────────┐
                    │   TÚ        │
                    └──────┬──────┘
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
         ▼                 ▼                 ▼
   ┌──────────┐     ┌──────────┐     ┌──────────┐
   │Smartphone│     │  Laptop  │     │  Tablet  │
   └────┬─────┘     └────┬─────┘     └────┬─────┘
        │                │                │
        └────────────────┼────────────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │  Cuentas en la Nube │
              │  Gmail, iCloud,     │
              │  Banco, Redes       │
              └─────────────────────┘
```

**Tu diagrama:**

```
[Dibuja aquí tu ecosistema digital]






```

---

## Paso 3: Análisis STRIDE de tu Cuenta Principal (35 min)

Selecciona tu cuenta más crítica (probablemente tu email principal) y aplica STRIDE:

### Cuenta seleccionada: **********\_**********

| STRIDE                     | ¿Es una amenaza real para ti? | Escenario específico | Probabilidad    | Impacto         |
| -------------------------- | ----------------------------- | -------------------- | --------------- | --------------- |
| **S**poofing               | ¿Sí/No?                       |                      | Baja/Media/Alta | Bajo/Medio/Alto |
| **T**ampering              | ¿Sí/No?                       |                      |                 |                 |
| **R**epudiation            | ¿Sí/No?                       |                      |                 |                 |
| **I**nfo Disclosure        | ¿Sí/No?                       |                      |                 |                 |
| **D**enial of Service      | ¿Sí/No?                       |                      |                 |                 |
| **E**levation of Privilege | ¿Sí/No?                       |                      |                 |                 |

---

## Paso 4: Matriz de Riesgos (20 min)

Basándote en tu análisis, ubica tus principales amenazas en la matriz:

```
         IMPACTO

         Alto    │           │           │           │
                 │           │           │           │
                 ├───────────┼───────────┼───────────┤
         Medio   │           │           │           │
                 │           │           │           │
                 ├───────────┼───────────┼───────────┤
         Bajo    │           │           │           │
                 │           │           │           │
                 └───────────┴───────────┴───────────┘
                    Baja       Media       Alta
                         PROBABILIDAD
```

### Top 3 Riesgos Identificados:

1. **Riesgo #1:** **********\_\_\_**********
   - Probabilidad: **\_** | Impacto: **\_**
2. **Riesgo #2:** **********\_\_\_**********
   - Probabilidad: **\_** | Impacto: **\_**
3. **Riesgo #3:** **********\_\_\_**********
   - Probabilidad: **\_** | Impacto: **\_**

---

## Paso 5: Plan de Mitigación (15 min)

Para cada riesgo identificado, propón mitigaciones:

### Riesgo #1: **********\_\_\_**********

| Mitigación | Dificultad          | Costo            | Prioridad       | ¿Ya implementado? |
| ---------- | ------------------- | ---------------- | --------------- | ----------------- |
|            | Fácil/Media/Difícil | Gratis/Bajo/Alto | Alta/Media/Baja | Sí/No/Parcial     |
|            |                     |                  |                 |                   |
|            |                     |                  |                 |                   |

### Riesgo #2: **********\_\_\_**********

| Mitigación | Dificultad | Costo | Prioridad | ¿Ya implementado? |
| ---------- | ---------- | ----- | --------- | ----------------- |
|            |            |       |           |                   |
|            |            |       |           |                   |
|            |            |       |           |                   |

### Riesgo #3: **********\_\_\_**********

| Mitigación | Dificultad | Costo | Prioridad | ¿Ya implementado? |
| ---------- | ---------- | ----- | --------- | ----------------- |
|            |            |       |           |                   |
|            |            |       |           |                   |
|            |            |       |           |                   |

---

## Paso 6: Acciones Inmediatas

Basándote en tu análisis, lista 5 acciones que puedes tomar **esta semana**:

1. [ ] ***
2. [ ] ***
3. [ ] ***
4. [ ] ***
5. [ ] ***

---

## 📊 Autoevaluación

Antes de entregar, verifica:

- [ ] Completé el inventario de al menos 3 dispositivos
- [ ] Listé al menos 5 cuentas importantes
- [ ] Identifiqué mis datos más valiosos
- [ ] Apliqué STRIDE a mi cuenta principal
- [ ] Ubiqué riesgos en la matriz
- [ ] Propuse mitigaciones concretas
- [ ] Definí acciones inmediatas

---

## 💡 Tips

- Sé honesto sobre tu situación actual de seguridad
- No subestimes el valor de tus datos personales
- Piensa en el "efecto dominó" - si pierdes acceso a tu email, ¿qué más se afecta?
- Las mejores mitigaciones son las que realmente vas a implementar

---

## ⚠️ Nota de Privacidad

Este ejercicio es personal. **No necesitas revelar información sensible real** en tu entrega. Puedes:

- Usar nombres genéricos ("cuenta bancaria" en vez del nombre del banco)
- Omitir detalles específicos
- Enfocarte en el análisis, no en los datos exactos

---

## ✅ Entregable

Documento completo con todos los pasos realizados.

**Formato de entrega:** Documento Markdown o PDF

**Nomenclatura:** `week-01-apellido-nombre-ejercicio02.md`

---

## 🔗 Navegación

|                     ⬅️ Anterior                     |             Siguiente ➡️              |
| :-------------------------------------------------: | :-----------------------------------: |
| [Identificar Amenazas](../01-identificar-amenazas/) | [Proyecto Semanal](../../3-proyecto/) |
