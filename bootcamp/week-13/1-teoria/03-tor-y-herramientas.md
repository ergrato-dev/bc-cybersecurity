# 🧅 Tor y herramientas

## 🎯 Objetivos

- Explicar qué ve cada nodo de la red Tor.
- Elegir una herramienta según de quién te proteges.
- Describir los límites del anonimato.

## 1. ¿Quién te ve?

HTTPS oculta el **contenido**, no el **destino** (semana 08). Tu proveedor de internet sabe a qué sitios vas. El sitio conoce tu IP. Una VPN cambia quién lo sabe: ahora lo ve la VPN (semana 07).

Tor busca que **nadie** tenga las dos mitades.

## 2. Capas

Tu mensaje pasa por tres nodos elegidos entre miles, operados por voluntarios. Se cifra tres veces y cada nodo quita una capa.

![Qué sabe cada nodo](../0-assets/03-tor.svg)

| Quién | Sabe quién eres | Sabe a dónde vas |
| --- | :---: | :---: |
| Tu proveedor de internet | ✅ | Solo que usas Tor |
| Nodo de entrada | ✅ | ❌ |
| Nodo intermedio | ❌ | ❌ |
| Nodo de salida | ❌ | ✅ |
| Sitio web | ❌ | ✅ (es él) |

El nodo de salida ve el tráfico tal como saldrá a internet: si el sitio no usa HTTPS, **lo lee**. Los servicios `.onion` evitan ese tramo, porque la conexión no sale de la red.

## 3. Límites

- **Iniciar sesión** con tu cuenta le dice al sitio quién eres.
- **Correlación**: quien observe a la vez tu conexión y la del destino puede comparar tiempos y tamaños.
- **Descargar y abrir** un documento fuera de Tor revela tu IP.
- **La escritura, los horarios y los hábitos** también identifican.
- Es más lento, y varios sitios lo bloquean o piden captchas.

La mayoría de las identificaciones que se conocen se debieron a errores de la persona, no a romper el cifrado.

### ¿Es legal?

En Colombia y en la mayoría de los países, usar Tor es legal. Lo usan periodistas, víctimas de violencia, activistas y personas en países con censura; también quienes cometen delitos. Un delito lo sigue siendo a través de Tor. En la red del trabajo o de la institución, respeta su política: puede prohibirlo.

## 4. Elegir según el caso

| Necesidad | Herramienta razonable |
| --- | --- |
| Menos publicidad que me sigue | Navegador con bloqueo de rastreo, como Firefox o Brave |
| Que la red Wi-Fi pública no vea mis destinos | VPN confiable |
| Que el sitio no sepa quién soy | Tor Browser, sin iniciar sesión |
| Que nadie lea mis mensajes | Cifrado de extremo a extremo, como Signal |
| Que mi correo no circule | Alias distinto por servicio |
| Que mi familia no vea el historial | Ventana privada: **solo** sirve para eso |

La **ventana privada** no te oculta del sitio, del proveedor ni del empleador. Es el malentendido más común de esta lista.

## 5. Hábitos que rinden más

1. No entregar el dato. El que no diste no se filtra.
2. Revisar permisos de aplicaciones: ubicación, micrófono, contactos.
3. Borrar cuentas que no usas.
4. Quitar metadatos antes de publicar fotos.
5. Tener claro **de quién** te proteges. Es el modelado de amenazas de la semana 01 aplicado a ti.

## ✅ Comprueba que lo entendiste

1. ¿Por qué hacen falta tres nodos y no uno?
2. Alguien usa Tor y entra a su cuenta de Facebook. ¿Qué logró y qué no?
3. ¿De qué te protege la ventana privada?

[← Huella y reidentificación](02-huella-y-reidentificacion.md) · [Siguiente: Ley 1581 →](04-ley-1581.md)
