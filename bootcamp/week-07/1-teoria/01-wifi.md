# 📶 Wi-Fi seguro

## 🎯 Objetivos

- Comparar WPA2 y WPA3 y explicar qué ataque frena cada uno.
- Explicar por qué una contraseña de Wi-Fi se puede adivinar sin conexión.
- Configurar una red doméstica o de una pequeña empresa con criterio.

## 1. Un medio compartido

En una red por cable hay que estar conectado para escuchar. En Wi-Fi, **cualquiera al alcance recibe la señal**. Toda la protección depende del cifrado.

| Estándar | Estado |
| --- | --- |
| Abierta | Sin cifrado, salvo que use OWE («Enhanced Open») |
| WEP | Roto desde 2001; se rompe en minutos |
| WPA (TKIP) | Retirado |
| WPA2 (AES-CCMP) | Aceptable con una contraseña fuerte |
| WPA3 (SAE) | Recomendado |

## 2. Cómo se conecta un equipo en WPA2

La contraseña y el nombre de la red (SSID) se convierten en una clave de 32 bytes:

```text
PMK = PBKDF2-HMAC-SHA1(contraseña, SSID, 4096 vueltas)
```

Luego, en el **saludo de cuatro pasos**, el equipo y el punto de acceso intercambian dos números aleatorios. Con la PMK y esos números, cada uno calcula las claves de esa sesión y envía un código (MIC) que demuestra que conoce la contraseña, sin decirla.

![Adivinar en WPA2 y en WPA3](../0-assets/01-wpa2-wpa3.svg)

**El problema**: los números y el código viajan a la vista. Quien los grabe puede probar contraseñas **en su equipo**, sin límite: calcula la PMK de cada candidata y compara el código. Es el ataque de diccionario de la semana 04.

El SSID actúa como sal. Si tu red se llama como sale de fábrica, puede haber tablas ya calculadas.

## 3. Qué cambia en WPA3

WPA3 reemplaza ese paso por **SAE**, un acuerdo de claves emparentado con Diffie-Hellman:

- Cada intento de adivinar exige **hablar con el punto de acceso**. Se acabó probar sin conexión.
- Tiene **secreto hacia adelante**: conocer la contraseña después no abre el tráfico grabado.
- Exige proteger las tramas de administración, lo que frena la **desautenticación** forzada.

El modo mixto WPA2/WPA3 conserva la debilidad para los equipos que se conectan por WPA2.

## 4. El gemelo malvado

Un atacante crea una red con el mismo nombre que la del café. Tu teléfono, que la recuerda, puede conectarse solo. Desde ahí puede mostrar un portal falso que pide tu correo y contraseña.

Defensas:

- Desactiva la conexión automática en redes públicas y olvida las que no uses.
- Un portal de Wi-Fi nunca necesita la clave de tu correo o banco.
- El HTTPS sigue protegiendo el contenido: **no ignores una advertencia de certificado** en una red ajena.
- Para algo delicado, usa los datos del celular.

En organizaciones, **WPA-Enterprise** (802.1X) da credenciales a cada persona. Al retirarse alguien, se desactiva una cuenta y no se cambia la clave de todos. Los equipos deben comprobar el certificado del servidor; si no, un gemelo captura credenciales.

### Caso: el ataque a TJX, 2005-2007

La cadena de tiendas usaba WEP en algunos locales. Los atacantes entraron por el Wi-Fi desde el estacionamiento, llegaron a la red central y extrajeron datos de decenas de millones de tarjetas. Fallaron dos cosas: el cifrado viejo y la **falta de separación** entre la red de la tienda y los sistemas centrales.

## 5. Lista para tu router

1. Cambia la clave de administración. No es la del Wi-Fi.
2. Usa WPA3, o WPA2 con AES. Desactiva WPS, sobre todo con PIN.
3. Contraseña de 16 caracteres o más, aleatoria. Con WPA2 es tu única defensa.
4. Actualiza el firmware. Si ya no recibe actualizaciones, reemplázalo.
5. Crea una **red de invitados** para visitas, televisores y cámaras.
6. Desactiva la administración desde internet.

Ocultar el nombre de la red o filtrar direcciones MAC no detiene a un atacante: ambas cosas se ven en el aire.

## ✅ Comprueba que lo entendiste

1. ¿Por qué grabar un saludo de WPA2 basta para atacar la contraseña?
2. Tu red usa WPA2 y clave `futbol2026`. ¿Qué cambias primero?
3. ¿Qué ventaja tiene una red de invitados para tu televisor?

[← Semana](../README.md) · [Siguiente: Firewalls y segmentación →](02-firewalls-y-segmentacion.md)
