# 🔒 Política de Seguridad

## Versiones Soportadas

Este proyecto es principalmente educativo. Las siguientes versiones reciben actualizaciones de seguridad:

| Versión | Soportada |
| ------- | --------- |
| main    | ✅ Sí     |
| < main  | ❌ No     |

---

## Reportar una Vulnerabilidad

### 🚨 NO reportes vulnerabilidades públicamente

**No** abras un Issue público para reportar vulnerabilidades de seguridad.

### 📧 Proceso de Reporte

1. **Envía un reporte privado** a través de [GitHub Security Advisories](https://github.com/epti-dev/bc-cybersecurity/security/advisories/new)

2. **Incluye en tu reporte**:

   - Descripción detallada de la vulnerabilidad
   - Pasos para reproducir el problema
   - Impacto potencial
   - Sugerencias de mitigación (si las tienes)

3. **Espera confirmación**: Responderemos dentro de 48 horas confirmando la recepción del reporte.

4. **Evaluación**: Evaluaremos la severidad usando CVSS v3.1 y te mantendremos informado del proceso.

5. **Resolución**: Una vez corregido, publicaremos un advisory de seguridad y te daremos crédito (si lo deseas).

---

## Qué Esperamos

### ✅ Reportes Válidos

- Vulnerabilidades en el código de los labs
- Configuraciones inseguras en ejemplos
- Dependencias con CVEs conocidos
- Scripts con problemas de seguridad

### ❌ No son vulnerabilidades de este proyecto

- Vulnerabilidades en DVWA, Juice Shop u otras apps vulnerables de práctica (eso es intencional)
- Problemas de seguridad en herramientas externas (nmap, burpsuite, etc.)
- Issues en tus propios sistemas mientras practicas

---

## 🎓 Contexto Educativo

Este bootcamp **enseña ciberseguridad**, lo que significa que:

1. **Incluimos aplicaciones intencionalmente vulnerables** (DVWA, Juice Shop) para práctica
2. **Mostramos ejemplos de código vulnerable** para enseñar qué evitar
3. **Documentamos técnicas de ataque** con fines educativos

Estas NO son vulnerabilidades a reportar - son parte del material educativo.

### Distinguir Material Educativo de Bugs Reales

| Es Educativo (no reportar)            | Es un Bug Real (reportar)                     |
| ------------------------------------- | --------------------------------------------- |
| Código SQL injectable en ejercicios   | Script de utilidad con SQL injection          |
| XSS en la carpeta `vulnerable-apps/`  | XSS en la documentación del repo              |
| Contraseñas débiles en labs           | Secrets hardcodeados en scripts de producción |
| Configuraciones inseguras en ejemplos | Permisos incorrectos en archivos del repo     |

---

## Mejores Prácticas de Seguridad

Este bootcamp enseña buenas prácticas de seguridad:

### ✅ Lo que enseñamos

- Autenticación robusta (MFA, contraseñas seguras)
- Criptografía moderna (AES-256, RSA, hashing seguro)
- Validación de inputs del usuario
- Defensa en profundidad
- Principio de mínimo privilegio
- Zero Trust Architecture
- Respuesta a incidentes
- Disclosure responsable

### ❌ Lo que evitamos

- Hardcodear secrets en código
- Almacenar contraseñas en texto plano
- Usar algoritmos criptográficos obsoletos
- Confiar en inputs sin validar
- Ejecutar código con privilegios excesivos

---

## 🛡️ Seguridad en los Labs

Para garantizar la seguridad durante las prácticas:

### Aislamiento Obligatorio

```bash
# ✅ CORRECTO: Docker con red aislada
docker compose up -d --network=isolated

# ❌ INCORRECTO: Exponer servicios vulnerables a la red
docker run -p 80:80 dvwa
```

### Checklist de Seguridad para Labs

- [ ] VMs/contenedores en red aislada (NAT o host-only)
- [ ] Sin conexión a internet desde apps vulnerables
- [ ] Snapshots antes de cada lab
- [ ] Destruir entornos después de usar
- [ ] Nunca usar credenciales reales en labs

---

## Dependencias

Mantenemos las dependencias actualizadas y monitoreamos vulnerabilidades conocidas usando:

- Dependabot (GitHub)
- Auditorías periódicas de seguridad
- Trivy para escaneo de contenedores

### Herramientas Externas

Las herramientas de seguridad mencionadas (nmap, burpsuite, etc.) deben descargarse de fuentes oficiales:

| Herramienta     | Fuente Oficial            |
| --------------- | ------------------------- |
| nmap            | https://nmap.org          |
| Wireshark       | https://wireshark.org     |
| Burp Suite      | https://portswigger.net   |
| Metasploit      | https://metasploit.com    |
| Hashcat         | https://hashcat.net       |
| John the Ripper | https://openwall.com/john |

---

## Contacto

Para cualquier pregunta relacionada con seguridad que no sea una vulnerabilidad, puedes abrir un [Discussion](https://github.com/epti-dev/bc-cybersecurity/discussions) en la categoría de Seguridad.

---

Gracias por ayudarnos a mantener este proyecto seguro para la comunidad educativa. 🙏

> **Recuerda**: La ética es la base de la ciberseguridad. Usa tus conocimientos para proteger, no para dañar.
