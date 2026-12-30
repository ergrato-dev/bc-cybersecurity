# 🧭 DNS seguro

## 🎯 Objetivos

- Explicar cómo se resuelve un nombre y dónde se puede mentir.
- Diferenciar DNSSEC de DNS cifrado.
- Usar DNS como defensa y como fuente de señales.

## 1. La libreta de direcciones

Escribes `tienda.example` y tu equipo necesita una IP. Pregunta a un **resolvedor** —el de tu proveedor, uno público o el de tu organización—, que recorre la jerarquía: raíz, `.example`, `tienda.example`. Luego guarda la respuesta en **caché** durante el tiempo que indique su TTL.

El DNS original no cifra ni autentica. Quien controle la respuesta decide **a dónde te conectas**.

| Ataque | Dónde actúa |
| --- | --- |
| Leer tus consultas | Red local, proveedor |
| Responder antes que el servidor real | Red local |
| Envenenar la caché del resolvedor | Afecta a todos sus usuarios |
| Cambiar el DNS del router | Toda la casa, si la clave era la de fábrica |
| Robar la cuenta del dominio | Todo el mundo |

![Dónde protege cada mecanismo](../0-assets/04-dns.svg)

### Caso: la falla de Kaminsky, 2008

Dan Kaminsky descubrió que se podía envenenar la caché de casi cualquier resolvedor en segundos, haciéndole consultas y enviándole respuestas falsas hasta acertar un número de 16 bits. Antes de publicarla, coordinó en secreto un parche simultáneo con los principales fabricantes. Es un ejemplo de **divulgación coordinada**. El parche agregó azar en el puerto de origen: hizo el ataque mucho más difícil, sin cambiar el protocolo.

## 2. Dos protecciones distintas

| | DNSSEC | DNS cifrado (DoT, DoH) |
| --- | --- | --- |
| Garantiza | Que la respuesta es **auténtica** | Que nadie **lee ni altera** en el camino |
| Cómo | Firmas del dueño del dominio | TLS hasta el resolvedor |
| Entre | Dominio y resolvedor | Tu equipo y el resolvedor |
| No protege | La privacidad | De un resolvedor que miente |

Se complementan. **DoT** usa el puerto 853 y **DoH** viaja como HTTPS por el 443.

DoH tiene una discusión legítima: protege la privacidad en redes ajenas, y también permite que una aplicación evada los controles de una organización. En una empresa se define un resolvedor propio, cifrado, y se configura en los equipos.

Aunque cifres el DNS, el nombre del sitio suele verse al iniciar TLS. **ECH** (*Encrypted Client Hello*) lo oculta y su adopción avanza.

## 3. ¿Y si me envían al servidor equivocado?

Si alguien altera el DNS y te lleva a otra IP, **HTTPS te avisa**: el impostor no tiene un certificado válido para ese nombre. Es defensa en profundidad, y por eso no se ignoran esas advertencias.

El caso más peligroso es que roben la **cuenta donde se registró el dominio**. Entonces controlan las respuestas legítimas y pueden obtener un certificado válido. Esa cuenta necesita MFA resistente a phishing y bloqueo de transferencia. Un registro **CAA** limita qué autoridades pueden emitir para tu dominio.

## 4. DNS como defensa

- **Filtrado**: un resolvedor que se niega a responder dominios de phishing o malware protege a todos los equipos de la red, incluidos televisores y cámaras.
- **Señales**: los registros de DNS muestran equipos que consultan dominios extraños cada pocos segundos. Suele ser malware llamando a casa.
- **Fuga por DNS**: se pueden sacar datos en consultas como `ZGF0b3M.atacante.example`. Nombres muy largos o demasiadas consultas al mismo dominio son una alerta.
- **Registros olvidados**: un subdominio que apunta a un servicio en la nube ya cancelado puede ser reclamado por otro. Se llama *subdomain takeover*. Haz inventario.

Los registros SPF, DKIM y DMARC de la semana 03 también son DNS.

## 5. En la red local: ARP

Dentro de la misma red, un equipo puede afirmar «yo soy el router» con mensajes ARP falsos y ponerse en medio. Los conmutadores administrables ofrecen protección (inspección dinámica de ARP). Y otra vez, el cifrado extremo a extremo limita el daño: por eso se trata toda red como **no confiable**.

## ✅ Comprueba que lo entendiste

1. ¿DNSSEC oculta qué sitios visitas?
2. Usas DoH y tu resolvedor miente. ¿Qué te protege todavía?
3. ¿Por qué la cuenta del registrador es tan crítica como el servidor?

[← SSH y VPN](03-ssh-y-vpn.md) · [Ejercicios →](../2-ejercicios/01-wpa2/README.md)
