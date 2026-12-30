# 👣 Rastreo

## 🎯 Objetivos

- Explicar cómo un tercero sigue a una persona entre sitios.
- Distinguir los usos de una cookie.
- Reconocer que los metadatos también son datos personales.

## 1. Privacidad no es secreto

La seguridad protege los datos de quien **no** debe verlos. La privacidad pregunta algo más: si quien los tiene **debía** recogerlos, para qué los usa y durante cuánto tiempo. Una empresa puede tener una seguridad excelente y no respetar tu privacidad.

«No tengo nada que ocultar» confunde ambas cosas. Cierras la puerta del baño sin estar haciendo nada malo. Y lo que hoy es inofensivo puede servir mañana para negarte un seguro, un empleo o una visa.

## 2. Cookies

Una **cookie** es un dato que el servidor le pide guardar al navegador y que este devuelve en cada visita. Sin ellas no habría sesiones ni carritos de compra.

| Tipo | Quién la pone | Uso habitual |
| --- | --- | --- |
| **Propia** | El sitio que visitas | Sesión, idioma, carrito |
| **De terceros** | Otro sitio incluido en la página | Publicidad, medición |

Un periódico, una tienda y un sitio de salud incluyen una imagen invisible del **mismo** anunciante. El navegador la pide, envía la cookie del anunciante y le informa en qué página está. El anunciante ve a la misma persona en los tres.

![Un tercero presente en varios sitios](../0-assets/01-rastreo.svg)

Safari y Firefox bloquean o aíslan estas cookies desde hace años. Chrome anunció que las eliminaría y en 2025 desistió. El rastreo se movió a otras técnicas.

## 3. Sin cookies

- **Huella del navegador**: la siguiente lección.
- **Correo con hash**: dos empresas calculan el hash de tu correo y comparan. El hash no anonimiza: quien ya tiene la lista de correos obtiene el mismo valor (semana 04).
- **Enlaces decorados**: `?fbclid=…` lleva un identificador de un sitio a otro.
- **Identificador publicitario** del teléfono, que comparten todas las aplicaciones.
- **Inicio de sesión** con una cuenta de red social.
- **Píxel en el correo**: avisa cuándo abriste el mensaje y desde qué IP.

Con esto trabajan los **intermediarios de datos** (*data brokers*): compran, cruzan y venden perfiles de personas que nunca trataron con ellos.

## 4. Metadatos

Son los datos **sobre** los datos: quién, cuándo, dónde, cuánto. No hace falta leer tus mensajes para saber que llamaste a un oncólogo y luego a tu familia.

Las fotos guardan fecha, modelo del teléfono y a menudo coordenadas. Los documentos guardan el autor y el historial.

### Caso: Strava, 2018

Esta aplicación deportiva publicó un mapa mundial con los recorridos sumados de sus usuarios, sin nombres. En zonas desérticas aparecieron rutas muy definidas: eran militares trotando alrededor de bases que no figuraban en los mapas. Ningún dato individual era secreto. El **conjunto** sí.

## 5. Interfaces que empujan

Los **patrones oscuros** son diseños que inducen a aceptar: «Aceptar todo» grande y verde, y rechazar escondido tras tres pantallas. Un consentimiento así se cuestiona legalmente, porque no es libre. Si diseñas formularios, dale a ambas opciones el mismo peso.

## ✅ Comprueba que lo entendiste

1. ¿Por qué el anunciante sabe en qué página estabas?
2. Una empresa dice «compartimos tu correo cifrado con hash, es anónimo». ¿Qué respondes?
3. ¿Qué metadatos produce el sistema de tu dominio?

[← Semana](../README.md) · [Siguiente: Huella y reidentificación →](02-huella-y-reidentificacion.md)
