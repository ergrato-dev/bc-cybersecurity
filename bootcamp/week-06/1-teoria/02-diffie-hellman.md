# 🤝 Diffie-Hellman

## 🎯 Objetivos

- Explicar cómo dos personas acuerdan un secreto en un canal vigilado.
- Describir el secreto hacia adelante.
- Reconocer por qué el intercambio necesita autenticación.

## 1. Un acuerdo a la vista de todos

Ana y Luis solo pueden hablar por un canal que Eva escucha completo. Quieren terminar con una clave que Eva no conozca. En 1976, Diffie y Hellman mostraron que es posible.

Una analogía con pinturas: ambos parten de un color común, público. Cada uno agrega su color secreto y envía la mezcla. Al recibir la del otro, vuelve a agregar su secreto. Los dos llegan al mismo color. Eva vio las mezclas, pero separarlas es muy difícil.

![Diffie-Hellman paso a paso](../0-assets/02-diffie-hellman.svg)

## 2. Con números

Valores públicos: `p = 23`, `g = 5`.

| | Ana | Luis |
| --- | --- | --- |
| Secreto | `a = 6` | `b = 15` |
| Envía | `5^6 mod 23 = 8` | `5^15 mod 23 = 19` |
| Calcula | `19^6 mod 23 = 2` | `8^15 mod 23 = 2` |

Ambos obtienen 2. Funciona porque `(g^b)^a = (g^a)^b`.

Eva conoce 23, 5, 8 y 19. Necesita hallar el exponente: es el **logaritmo discreto**. Con 23 prueba a mano. Con los tamaños reales, no hay método práctico conocido.

La versión actual, **X25519**, usa una curva elíptica: la misma idea con claves de 32 bytes.

El resultado no se usa directamente como clave. Pasa por una función de derivación, como **HKDF**, que lo convierte en una o varias claves uniformes. Aquí no hace falta que sea lenta: el secreto ya es impredecible, a diferencia de una contraseña.

## 3. Secreto hacia adelante

Compara dos diseños:

- **Cifrar la clave con la pública RSA del servidor.** Alguien graba el tráfico durante años. Un día roba la clave privada del servidor y abre **todo** lo grabado.
- **Diffie-Hellman con secretos nuevos en cada conexión**, que se borran al terminar. Robar la clave del servidor no abre conversaciones pasadas: los secretos ya no existen.

La segunda propiedad se llama **secreto hacia adelante** (*forward secrecy*). TLS 1.3 la exige; por eso eliminó el primer diseño.

### Caso: Heartbleed, 2014

Una falla en OpenSSL permitía leer fragmentos de la memoria de un servidor, a veces con su clave privada. Los sitios que usaban RSA para acordar claves quedaron con su **tráfico pasado** expuesto si alguien lo había grabado. Los que usaban Diffie-Hellman efímero, no.

## 4. El intermediario

Diffie-Hellman protege de quien **escucha**. No protege de quien **se mete en medio**:

1. Ana envía su valor. Mallory lo intercepta y envía el suyo a Luis.
2. Luis responde. Mallory lo intercepta y envía el suyo a Ana.
3. Ana comparte un secreto con Mallory, y Luis otro. Mallory descifra, lee, cambia y vuelve a cifrar.

Las matemáticas funcionaron. Lo que faltó fue saber **con quién** se hizo el acuerdo. El remedio es que cada parte firme su valor con una clave que la otra pueda comprobar. Eso lleva a las firmas y, después, a los certificados.

> Los «códigos de seguridad» que WhatsApp y Signal permiten comparar con tu contacto sirven para esto: detectar a un intermediario.

## ✅ Comprueba que lo entendiste

1. ¿Qué ve Eva y qué le falta?
2. Un servicio dice «ciframos con RSA de 4096 bits». ¿Qué le preguntarías sobre el tráfico grabado?
3. ¿Por qué una clave más larga no detiene a Mallory?

[← Claves públicas](01-claves-publicas.md) · [Siguiente: Firmas digitales →](03-firmas-digitales.md)
