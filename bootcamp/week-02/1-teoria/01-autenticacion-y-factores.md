# 🔑 Autenticación y factores

## 🎯 Objetivos

- Distinguir identificación, autenticación y autorización.
- Clasificar métodos por factor y reconocer cuándo hay de verdad más de uno.
- Relacionar cada ataque a cuentas con el control que lo frena.

## 1. Tres preguntas distintas

Cuando entras a un sistema se responden tres preguntas, en este orden:

| Paso | Pregunta | Ejemplo |
| --- | --- | --- |
| Identificación | ¿Quién dices ser? | Escribes tu correo |
| Autenticación | ¿Puedes demostrarlo? | Escribes tu contraseña o usas tu huella |
| Autorización | ¿Qué puedes hacer? | Ves tus notas, pero no las de otros |

Confundirlas produce fallas reales. Si una aplicación comprueba que iniciaste sesión, pero no que la factura 1042 es tuya, la autenticación funciona y la autorización no. Ese segundo problema se estudia en la semana 10.

## 2. Los factores

Un **factor** es un tipo de prueba:

- **Algo que sabes**: contraseña, PIN.
- **Algo que tienes**: teléfono con una clave guardada, llave de seguridad, tarjeta.
- **Algo que eres**: huella, rostro.

La **autenticación multifactor (MFA)** exige pruebas de **dos tipos distintos**. Contraseña más pregunta secreta no es MFA: ambas son cosas que sabes, y quien roba una suele poder averiguar la otra.

La biometría tiene un límite particular: no se puede cambiar. Por eso, en un diseño correcto la huella no viaja al servidor. Solo desbloquea, dentro de tu dispositivo, una clave que es la que realmente te autentica.

> **Piénsalo**: el cajero automático pide tarjeta y PIN. ¿Cuántos factores son? ¿Y si alguien clona la tarjeta?

## 3. Cómo se pierden las cuentas

| Ataque | Cómo funciona | Qué lo frena |
| --- | --- | --- |
| Fuerza bruta en línea | Prueba muchas claves contra el formulario | Límite de intentos, MFA |
| Password spraying | Prueba una clave común contra muchas cuentas | Lista de claves prohibidas, alertas, MFA |
| Credential stuffing | Reutiliza pares usuario/clave filtrados de otro sitio | Claves únicas, detección de filtradas, MFA |
| Phishing | Te lleva a un sitio falso y captura lo que escribes | Passkeys, gestor de contraseñas |
| Robo de la base de datos | Descifra los hashes sin conexión | Buen almacenamiento (semana 04), claves largas |
| Robo de sesión | Copia la cookie después de que entras | Dispositivo sano, sesiones cortas |

Dos detalles importan:

1. **En línea o sin conexión.** Contra un formulario, el servidor puede frenar al atacante. Con la base de datos robada, el único límite es su equipo: puede probar miles de millones de claves por segundo si el hash es rápido.
2. **Password spraying evita el bloqueo por cuenta.** Hace un solo intento por usuario, así que ningún contador individual se dispara. Hay que mirar también los fallos por origen y en conjunto.

### Caso: 23andMe, 2023

Atacantes usaron credenciales filtradas de otros sitios para entrar a unas 14.000 cuentas del servicio de genética. Desde ellas, una función para compartir datos con parientes les permitió ver información de cerca de 6,9 millones de personas. No hubo falla en el cifrado: hubo claves reutilizadas y MFA opcional.

**Lección**: una cuenta comprometida puede exponer a quienes confían en ella, no solo a su dueño.

## 4. Niveles de garantía

No todos los sistemas necesitan la misma fuerza. NIST SP 800-63B-4, publicada en 2025, define tres niveles:

| Nivel | Exige | Uso razonable |
| --- | --- | --- |
| AAL1 | Un factor | Foro, boletín |
| AAL2 | Dos factores y ofrecer una opción resistente al phishing | Notas, historias clínicas, compras |
| AAL3 | Clave en hardware, no exportable y resistente al phishing | Administración de infraestructura crítica |

El nivel se elige por el **daño posible**, con el threat modeling de la semana 01. Un blog no necesita lo mismo que una nómina.

## 5. El eslabón olvidado: la recuperación

De poco sirve una passkey si «olvidé mi contraseña» envía un enlace a un correo sin MFA. **La cuenta es tan fuerte como su camino de recuperación más débil.** Al revisar un sistema, pregunta siempre:

- ¿Cómo entra alguien que perdió su teléfono?
- ¿Puede un agente de soporte restablecer el acceso con datos que están en redes sociales?
- ¿Avisa el sistema al dueño cuando cambian la clave o el segundo factor?

El mensaje de respuesta también importa. «Ese correo no existe» le confirma a un atacante qué cuentas hay. Es mejor un texto igual en ambos casos: «Si la cuenta existe, enviamos un mensaje».

## ✅ Comprueba que lo entendiste

1. ¿Contraseña y código enviado al correo son dos factores? Explica de qué depende.
2. ¿Por qué bloquear una cuenta tras cinco fallos no detiene el password spraying?
3. ¿Qué efecto dañino puede causar un bloqueo permanente por fallos? Piensa en disponibilidad.

[← Semana](../README.md) · [Siguiente: Contraseñas y gestores →](02-contrasenas-y-gestores.md)
