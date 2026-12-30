# 🔒 Cómo funciona TLS

## 🎯 Objetivos

- Describir el saludo de TLS 1.3 con las piezas de las semanas 04 a 06.
- Decir qué protege TLS y qué queda a la vista.
- Reconocer versiones y opciones retiradas.

## 1. Las piezas ya las conoces

**HTTPS** es HTTP dentro de **TLS**. TLS da tres garantías a la conexión:

| Garantía | Con qué | Semana |
| --- | --- | --- |
| Nadie lee | Cifrado autenticado: AES-GCM o ChaCha20-Poly1305 | 05 |
| Nadie altera | El mismo cifrado autenticado | 05 |
| Hablas con quien crees | Certificado y firma | 06 |

La clave se acuerda con Diffie-Hellman efímero: hay secreto hacia adelante.

## 2. El saludo de TLS 1.3

![Saludo de TLS 1.3](../0-assets/01-saludo.svg)

1. **ClientHello.** El navegador envía sus opciones, el nombre del sitio (SNI) y su valor de Diffie-Hellman.
2. **ServerHello.** El servidor elige y envía su valor. **Desde aquí todo va cifrado.**
3. **Certificado y firma.** El servidor envía su cadena y firma el resumen de toda la conversación. Demuestra que tiene la clave privada y que nadie alteró los mensajes previos.
4. **Fin.** El navegador comprueba cadena, nombre, fechas y firma. Recién entonces envía la petición.

Es un solo viaje de ida y vuelta antes de los datos. TLS 1.2 necesita dos.

La firma cubre **toda** la conversación. Si un intermediario borra opciones fuertes del primer mensaje para forzar una débil —un ataque de **degradación**—, los resúmenes no coinciden y la conexión se corta.

## 3. Qué se ve desde fuera

| A la vista | Cifrado |
| --- | --- |
| IP de origen y destino | Ruta: `/historia-clinica/81` |
| Nombre del sitio (SNI), salvo con ECH | Cookies, contraseñas, formularios |
| Tamaño y ritmo del tráfico | Contenido de la respuesta |

Una dirección como `https://tienda.example/pagar?tarjeta=4111…` viaja cifrada, pero queda en el historial del navegador y en los registros del servidor. **Los datos sensibles no van en la URL.**

## 4. Versiones

| Versión | Estado |
| --- | --- |
| SSL 2, SSL 3 | Rotas |
| TLS 1.0, 1.1 | Retiradas en 2021 (RFC 8996) |
| TLS 1.2 | Aceptable, si se eligen bien los algoritmos |
| TLS 1.3 | Recomendada |

TLS 1.3 no agregó opciones: **quitó** las peligrosas. Sin RSA para acordar claves, sin CBC, sin RC4, sin compresión. Quedaron cinco conjuntos de cifrado, todos autenticados. Una configuración con menos opciones tiene menos formas de quedar mal.

### Caso: Logjam, 2015

Muchos servidores aún aceptaban un Diffie-Hellman de 512 bits, herencia de las leyes estadounidenses de los noventa que limitaban la criptografía exportable. Un intermediario podía forzar esa opción y romperla. Una debilidad creada **a propósito** afectó a internet veinte años después. Es el argumento técnico contra las «puertas traseras solo para los buenos».

## 5. Los dos extremos

TLS protege **el camino**, no los extremos. Al llegar, el servidor lee todo. Si tu tráfico pasa por un proveedor que termina el TLS —una red de distribución, un balanceador—, este ve el contenido y después abre otra conexión hacia tu servidor. Esa segunda conexión **también** debe ir cifrada.

**TLS mutuo** (mTLS) agrega un certificado al cliente. Es útil entre servicios: cada uno demuestra quién es.

## ✅ Comprueba que lo entendiste

1. ¿En qué momento sabe tu navegador que habla con el sitio correcto?
2. Tu proveedor de internet, ¿sabe qué página leíste en Wikipedia? ¿Y que visitaste Wikipedia?
3. ¿Por qué quitar opciones hizo más seguro a TLS 1.3?

[← Semana](../README.md) · [Siguiente: HTTPS en producción →](02-https-en-produccion.md)
