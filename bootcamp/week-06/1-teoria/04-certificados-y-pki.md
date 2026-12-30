# 📜 Certificados y PKI

## 🎯 Objetivos

- Explicar qué afirma un certificado y quién lo respalda.
- Recorrer una cadena de confianza y ubicar sus puntos débiles.
- Describir emisión, vencimiento y revocación.

## 1. Un carné para una clave

Un **certificado** es un documento firmado que dice: «esta clave pública pertenece a este nombre». El formato común es **X.509**.

| Campo | Ejemplo |
| --- | --- |
| Sujeto y nombres (SAN) | `tienda.example` |
| Clave pública | La del servidor |
| Emisor | La autoridad que lo firma |
| Validez | Desde y hasta |
| Usos permitidos | Servidor web, firma, ¿puede emitir otros? |
| Firma | De la autoridad |

El certificado es **público**. Tenerlo no permite hacerse pasar por nadie: falta la clave privada.

## 2. La cadena de confianza

Tu sistema trae una lista de unas 150 **autoridades de certificación raíz** (CA). Confías en ellas porque el fabricante las incluyó.

![Cadena de confianza](../0-assets/04-cadena.svg)

- La **raíz** se firma a sí misma y se guarda desconectada.
- La **intermedia** emite el día a día. Si se compromete, se revoca sin reemplazar la raíz en todos los equipos.
- El certificado **final** identifica al servidor y **no puede emitir otros**.

Al conectarte, tu navegador comprueba:

1. ¿Cada certificado está firmado por el siguiente, hasta una raíz conocida?
2. ¿Los intermedios tienen permiso para emitir?
3. ¿El nombre coincide con el del sitio?
4. ¿Está vigente?
5. ¿Fue revocado?

Y el servidor demuestra que tiene la clave privada al firmar un dato de esa conexión.

> El candado dice que hablas **con ese dominio** y en privado. No dice que el dominio sea honesto. `banc0lombia.example` también puede tener un certificado válido.

## 3. Cómo se obtiene

Con **Let's Encrypt** es gratis y automático. El protocolo **ACME** pide demostrar control del dominio, por ejemplo publicando un archivo en él. Las CA comprueban el dominio, no tus intenciones.

La validez se acorta: los navegadores acordaron reducirla por etapas hasta **47 días en 2029**. Renovar a mano deja de ser viable: hay que automatizar.

## 4. Cuando algo sale mal

Si roban una clave privada, el certificado sigue pareciendo válido hasta vencer. **Revocar** es avisarlo antes, por listas (CRL) o consultas (OCSP). En la práctica funciona a medias, y por eso se prefieren vidas cortas.

**Certificate Transparency** exige publicar cada certificado emitido en registros abiertos. Puedes consultar los de tu dominio y descubrir uno que no pediste.

### Caso: DigiNotar, 2011

Un atacante entró a esta CA neerlandesa y emitió cientos de certificados falsos, entre ellos uno para `*.google.com`. Se usó para interceptar a cientos de miles de usuarios en Irán. Los navegadores retiraron su confianza y la empresa quebró en semanas.

**Lección**: cualquier CA de la lista puede emitir para **cualquier** dominio. La cadena vale lo que su eslabón más débil. De este caso nació, en buena parte, Certificate Transparency.

## 5. Una CA propia

Tiene sentido para servicios **internos**: los equipos de la organización confían en una raíz de la casa. En el ejercicio 03 montarás una.

Es una responsabilidad grande: quien robe esa clave puede hacerse pasar por cualquier sitio ante esos equipos. Por eso instalar un certificado raíz «para que funcione el wifi» o una aplicación es una decisión delicada.

## 6. Alternativas al modelo de CA

- **Confiar la primera vez** (TOFU): SSH recuerda la clave del servidor y avisa si cambia. Lo usarás en la semana 07.
- **Red de confianza**: en GPG, las personas firman las claves de otras.
- **Fijar la clave** (*pinning*): la aplicación solo acepta una clave concreta. Es fuerte, y si se pierde la clave la aplicación deja de funcionar.

## ✅ Comprueba que lo entendiste

1. Alguien copia el certificado de tu sitio. ¿Puede suplantarlo?
2. ¿Por qué la raíz no firma directamente los certificados de los sitios?
3. Una aplicación te pide instalar un certificado raíz. ¿Qué podría hacer su dueño?

[← Firmas digitales](03-firmas-digitales.md) · [Ejercicios →](../2-ejercicios/01-rsa-y-diffie-hellman/README.md)
