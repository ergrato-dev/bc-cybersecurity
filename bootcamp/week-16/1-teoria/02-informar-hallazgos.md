# 📝 Informar hallazgos

## 🎯 Objetivos

- Escribir un hallazgo que otra persona pueda repetir y corregir.
- Asignar una severidad que se pueda defender.
- Dirigirse a dos lectores distintos.

## 1. El producto es el informe

Nadie corrige lo que no entiende. Una falla grave mal explicada se queda abierta; una mediana bien explicada se arregla el mismo día.

El informe tiene dos lectores:

- **Quien decide**: lee una página. Quiere saber qué puede pasar, qué tan probable es y qué hacer primero.
- **Quien corrige**: necesita pasos exactos, causa y propuesta.

## 2. Anatomía de un hallazgo

![Partes de un hallazgo](../0-assets/02-hallazgo.svg)

| Parte | Ejemplo |
| --- | --- |
| **Título** | Un cliente puede leer solicitudes de otros clientes |
| **Severidad** | Media, 6.5 (`AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N`) |
| **Dónde** | `GET /solicitudes/<id>` |
| **Pasos** | 1. Entrar como `ana`. 2. Pedir la 82, que es de `luis`. 3. Responde 200 con el texto |
| **Impacto** | Cualquier cliente con cuenta puede leer las solicitudes de todos, que incluyen datos de salud |
| **Causa** | La ruta comprueba la sesión y no el dueño |
| **Corrección** | Filtrar por dueño en la consulta; responder 404 |
| **Comprobación** | La prueba `test_ajena` |

El título dice **qué puede hacer alguien**, no el nombre técnico. «IDOR en /solicitudes» no le dice nada a quien decide.

## 3. Severidad

Usa CVSS (semana 12) como punto de partida y ajusta con el contexto, **explicándolo**. Si todo es crítico, el informe pierde credibilidad. También se informa lo que **resistió**: «se probó inyección en 14 campos sin resultado».

Un hallazgo sin confirmar se marca así. Copiar la salida de una herramienta sin comprobarla traslada tu trabajo a quien lee.

## 4. Cuidar la evidencia

- Oculta datos personales, claves y tokens en capturas y ejemplos.
- El informe es un mapa para entrar: se entrega cifrado y a personas concretas.
- Escribe sin culpar. «La ruta no comprueba el dueño», y no «el desarrollador olvidó…».

## 5. Fuera de un contrato

Si encuentras una falla por accidente en un sitio ajeno, detente y usa su canal: busca `/.well-known/security.txt` o su política de divulgación. Lo viste en la semana 09. No pidas dinero a cambio de callar: eso es extorsión.

## ✅ Comprueba que lo entendiste

1. Reescribe para la gerencia: «XSS almacenado en el campo título».
2. ¿Qué parte del hallazgo permite saber si quedó corregido?
3. ¿Por qué se informa también lo que resistió?

[← Pentesting básico](01-pentesting-basico.md) · [Siguiente: Capture The Flag →](03-ctf.md)
