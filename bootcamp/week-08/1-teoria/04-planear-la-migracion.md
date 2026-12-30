# 🗺️ Planear la migración

## 🎯 Objetivos

- Construir un inventario criptográfico.
- Priorizar sistemas según la vida útil del dato.
- Diseñar para poder cambiar de algoritmo.

## 1. No es la primera vez

La industria ya cambió de MD5 a SHA-1 y de SHA-1 a SHA-2. La debilidad de SHA-1 se conocía desde 2005; los navegadores dejaron de aceptarlo en 2017. **Doce años**, y era un cambio más simple. Migrar tarda porque nadie sabe dónde está todo.

## 2. Inventario

La primera pregunta es: **¿dónde usamos criptografía?** Suele estar en más lugares de los que se recuerdan.

| Lugar | Ejemplos |
| --- | --- |
| En tránsito | HTTPS, VPN, SSH, correo, conexión a la base de datos |
| En reposo | Discos, copias de seguridad, campos |
| Identidad | Certificados, tokens, inicio de sesión único |
| Integridad | Actualizaciones, firmas de documentos |
| Terceros | Pasarela de pagos, nube, aplicaciones contratadas |
| Dispositivos | Cámaras, datáfonos, sensores |

De cada uno se anota: algoritmo, tamaño de clave, quién lo mantiene, si se puede actualizar y **cuántos años debe durar el secreto**. Existe un formato para compartirlo, el **CBOM**, pariente del SBOM que verás en la semana 12.

## 3. Priorizar

![Orden de migración](../0-assets/04-prioridad.svg)

1. **Tráfico con datos de larga vida**: salud, jurídico, identidad. Migra el acuerdo de claves a un híbrido.
2. **Dispositivos que no se actualizan** y durarán diez años. La decisión se toma **al comprar**.
3. **Firmas de larga vida**: arranque, documentos con valor legal.
4. **Lo demás**: llegará con las actualizaciones normales.

Con frecuencia, el primer paso es **actualizar**. Un servidor con OpenSSL 3.5 ya ofrece `X25519MLKEM768` sin tocar la aplicación.

### Fechas de referencia

NIST propuso, en el borrador IR 8547, dejar de recomendar RSA y curvas de seguridad 112 bits después de **2030** y retirar RSA y curvas elípticas por completo después de **2035**. Son fechas para entidades de Estados Unidos, y sirven de referencia al resto.

## 4. Agilidad criptográfica

Un sistema es **ágil** si puede cambiar de algoritmo sin rediseñarse. Ya aplicaste la idea: el formato de Argon2id de la semana 04 lleva algoritmo y parámetros, y por eso se pueden subir.

- **Guarda qué algoritmo usaste** junto a cada dato: `{"version": 2, "alg": "…"}`.
- **Concentra** la criptografía en un módulo, en lugar de repartirla por el código.
- **Lee lo viejo, escribe lo nuevo** durante la transición.
- **Deja espacio**: una columna de 64 bytes para la firma no admite 3.309.
- **Lista cerrada**: tu sistema decide qué algoritmos acepta. Si el mensaje elige sin límites, vuelve el ataque `alg: none` de la semana 06.

Agilidad no es aceptar de todo. Es poder **cambiar** con rapidez y **apagar** lo viejo.

### Caso: DigiCert, 2024

Esta autoridad descubrió que había omitido un guion bajo en una comprobación de dominios. Las reglas le daban 24 horas para revocar más de 80.000 certificados. Muchos clientes no pudieron reemplazarlos a tiempo: lo hacían a mano, o no sabían dónde estaban instalados. Quien tenía inventario y automatización lo resolvió en una tarde. La migración poscuántica será igual, a mayor escala.

## 5. Lo que no debes hacer

- Implementar ML-KEM por tu cuenta. Usa la biblioteca de tu plataforma.
- Comprar por miedo. Pregunta por el estándar concreto (FIPS 203, 204, 205) y por el modo híbrido.
- Descuidar lo de hoy. Es mucho más probable que te roben datos con phishing o una inyección SQL que con un computador cuántico.

## ✅ Comprueba que lo entendiste

1. ¿Qué dato de tu dominio debe seguir en secreto dentro de 15 años?
2. ¿Por qué los dispositivos van antes que el sitio web en algunos casos?
3. ¿En qué se diferencia ser ágil de aceptar cualquier algoritmo?

[← Amenaza cuántica](03-amenaza-cuantica.md) · [Ejercicios →](../2-ejercicios/01-espiar-http-y-https/README.md)
