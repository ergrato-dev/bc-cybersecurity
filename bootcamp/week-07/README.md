# 📡 Semana 07: Redes seguras

![Una red dividida en zonas con los accesos permitidos entre ellas](0-assets/02-zonas.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar qué ataque frena WPA3 y por qué WPA2 depende de la contraseña
- Escribir una política de accesos y hacerla cumplir con un firewall
- Usar SSH con claves, comprobar la identidad del servidor y endurecerlo
- Decir con precisión qué protege una VPN
- Distinguir DNSSEC, DNS cifrado y HTTPS

## 📚 Requisitos previos

- [Semana 06](../week-06/README.md): Diffie-Hellman y firmas
- Direcciones IP, puertos y la idea de cliente y servidor
- [Entorno de prácticas](../../labs/README.md): reconstruye la imagen, esta semana agrega `ssh` y `nftables`

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Wi-Fi seguro](1-teoria/01-wifi.md) | WPA2, WPA3, gemelo malvado, router | 45 min |
| 2 | [Firewalls y segmentación](1-teoria/02-firewalls-y-segmentacion.md) | Estado, denegar por defecto, zonas | 45 min |
| 3 | [SSH y VPN](1-teoria/03-ssh-y-vpn.md) | Huellas, claves, endurecimiento, WireGuard | 45 min |
| 4 | [DNS seguro](1-teoria/04-dns-seguro.md) | DNSSEC, DoH, DNS como defensa | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [WPA2 sin conexión](2-ejercicios/01-wpa2/README.md) | Simular un saludo y adivinar la clave | 60 min |
| 2 | [SSH](2-ejercicios/02-ssh/README.md) | Huellas, claves y cambio de identidad | 75 min |
| 3 | [Firewall](2-ejercicios/03-firewall/README.md) | Corregir reglas y probar desde dos redes | 75 min |

### 3. Proyecto (3,5 horas)

[Una red para tu dominio](3-proyecto/README.md): definir quién llega a qué, hacerlo cumplir con `nftables` y auditar la configuración de SSH.

### 4. Recursos y glosario

- [Documentación oficial](4-recursos/webgrafia/README.md)
- [Libros y guías gratuitos](4-recursos/ebooks-free/README.md)
- [Glosario](5-glosario/README.md): de aquí salen las preguntas del quiz de la siguiente clase
- [Rúbrica de evaluación](rubrica-evaluacion.md)

## ⏱️ Distribución del tiempo

| Actividad | Tiempo |
| --- | --- |
| Teoría | 3 h |
| Ejercicios | 3,5 h |
| Proyecto | 3,5 h |
| **Total** | **10 h** |

## 📌 Entregables

1. Ejercicios resueltos, con las respuestas a las preguntas de cada paso.
2. Proyecto, con `USO-IA.md`.
3. Quiz y sustentación en la clase siguiente. Lo que no puedas explicar o modificar en vivo no suma.

## ⚠️ Nota ética

Practica solo en los contenedores del laboratorio y en tu propia red. Capturar tráfico, crear redes falsas o explorar puertos de equipos ajenos sin autorización escrita es delito.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 06](../week-06/README.md) | [🏠 Bootcamp](../README.md) | [Semana 08](../week-08/README.md) |

<p align="center"><em>Semana 7 de 16 • Redes seguras</em></p>
