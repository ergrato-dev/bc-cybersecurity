---
name: 🔬 Lab Request
about: Solicitar un nuevo laboratorio práctico
title: '[LAB] '
labels: lab, enhancement
assignees: ''
---

## 🔬 Nombre del Lab

Nombre descriptivo para el laboratorio.

## 🎯 Objetivo de Aprendizaje

¿Qué habilidad o concepto de seguridad aprenderá el estudiante?

## 📋 Descripción

Descripción detallada de lo que incluiría el lab.

## 🛠️ Herramientas Involucradas

- [ ] nmap
- [ ] hashcat / john
- [ ] wireshark
- [ ] burpsuite
- [ ] metasploit
- [ ] openssl
- [ ] sqlmap
- [ ] Otra: ****\_\_\_****

## 🐳 Entorno Docker

### Servicios Necesarios

```yaml
# Ejemplo de configuración Docker
services:
  vulnerable-app:
    image: xxx
    ports:
      - '8080:80'
```

### Requisitos de Red

- [ ] Red aislada (obligatorio para apps vulnerables)
- [ ] Acceso a internet (solo para descargas)
- [ ] Múltiples contenedores

## 📍 Semana Propuesta

¿En qué semana del bootcamp encaja este lab?

- [ ] Week 01-02: Securing Accounts
- [ ] Week 03-04: Securing Data (Criptografía)
- [ ] Week 05: Securing Systems (Redes)
- [ ] Week 06-07: Securing Software (Vulnerabilidades)
- [ ] Week 08: CTF / Proyecto Final

## ⏱️ Tiempo Estimado

¿Cuánto tiempo debería tomar completar el lab?

- [ ] 15-30 minutos
- [ ] 30-60 minutos
- [ ] 1-2 horas
- [ ] Más de 2 horas

## 📊 Nivel de Dificultad

- [ ] 🟢 Básico
- [ ] 🟡 Intermedio
- [ ] 🔴 Avanzado

## ⚠️ Consideraciones de Seguridad

### Advertencias Necesarias

- [ ] Requiere red aislada
- [ ] No usar en sistemas de producción
- [ ] Solo con autorización explícita
- [ ] Destruir entorno después de usar

### Tipo de Técnica

- [ ] Defensiva (blue team)
- [ ] Ofensiva controlada (red team - solo en labs)
- [ ] Análisis/Forense
- [ ] Mixta

## 🔗 Referencias

- Documentación o recursos relacionados
- CVEs específicos (si aplica)
- OWASP, MITRE ATT&CK referencias

## 📋 Estructura Propuesta

```
2-ejercicios/XX-nombre-lab/
├── README.md           # Instrucciones paso a paso
├── docker-compose.yml  # Entorno del lab
├── files/              # Archivos necesarios
│   ├── wordlist.txt
│   └── config/
└── hints/              # Pistas opcionales
    └── hint-1.md
```

## ✅ Checklist

- [ ] El lab tiene propósito educativo claro
- [ ] Incluye instrucciones paso a paso
- [ ] El entorno es aislado y seguro
- [ ] Incluye cleanup/destrucción del entorno
- [ ] Tiene advertencias éticas apropiadas
