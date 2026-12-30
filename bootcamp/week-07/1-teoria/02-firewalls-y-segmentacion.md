# 🧱 Firewalls y segmentación

## 🎯 Objetivos

- Leer y escribir reglas de filtrado con estado.
- Aplicar «denegar por defecto» de entrada y de salida.
- Diseñar zonas que limiten el avance de un atacante.

## 1. Lo mínimo sobre una conexión

Un paquete lleva una dirección IP de origen y otra de destino, y un **puerto** en cada lado. La IP dice qué equipo; el puerto, qué programa.

| Puerto | Servicio |
| --- | --- |
| 22 | SSH |
| 53 | DNS |
| 80 / 443 | HTTP / HTTPS |
| 5432 | PostgreSQL |

Un puerto está **abierto** si un programa escucha en él. La primera defensa no es el firewall: es **no tener programas escuchando sin necesidad**, o que escuchen solo en `127.0.0.1`.

## 2. Qué hace un firewall

Compara cada paquete con una lista de reglas y lo acepta o lo descarta. Uno **con estado** recuerda las conexiones: si tu equipo inició una, deja pasar la respuesta sin una regla para ella.

Así se ve en **nftables**, el firewall de Linux:

```text
table inet filtro {
  chain entrada {
    type filter hook input priority 0; policy drop;

    ct state established,related accept
    iif lo accept
    tcp dport 443 accept
    ip saddr 172.28.10.0/24 tcp dport 22 accept
  }
}
```

Se lee así: descarta todo lo que entra, **excepto** respuestas a conexiones existentes, tráfico interno del equipo, HTTPS desde cualquier lugar y SSH solo desde la red de oficina.

Detalles que causan fallas:

- **`policy drop`** es la que deniega por defecto. Sin ella, lo no contemplado pasa.
- **El orden importa**: la primera regla que acepta o descarta decide dentro de esa cadena.
- **`inet`** cubre IPv4 e IPv6. Un error común es filtrar IPv4 y dejar IPv6 abierto.
- **`drop`** calla y **`reject`** responde. En redes internas, `reject` facilita diagnosticar.
- Al cambiar reglas de un equipo remoto, asegúrate de no cortar tu propia conexión SSH.

> **Docker** agrega sus propias reglas. Al publicar `-p 5432:5432`, el puerto puede quedar accesible desde fuera aunque tu firewall parezca bloquearlo. Publica en `127.0.0.1:5432:5432` si solo lo necesitas en tu equipo.

## 3. También de salida

Casi todos filtran la entrada y olvidan la salida. Cuando un equipo se infecta, el malware **llama hacia afuera** para recibir órdenes y sacar datos. Un servidor de base de datos no tiene motivos para conectarse a internet. Si solo se le permite lo necesario, el ataque se corta o al menos deja rastro.

## 4. Segmentar

Una red **plana** es una casa sin puertas internas: quien entra por la ventana del baño llega a la caja fuerte. **Segmentar** es dividir en zonas y controlar el paso.

![Una red por zonas](../0-assets/02-zonas.svg)

| Zona | Qué hay | Quién entra |
| --- | --- | --- |
| Pública (DMZ) | Servidor web | Internet, solo 443 |
| Oficina | Equipos del personal | Nadie desde internet |
| Datos | Base de datos | Solo el servidor web, solo 5432 |
| Invitados | Visitas, televisores | Nadie; solo sale a internet |

La pregunta para cada flecha es: **¿quién necesita hablar con quién, y por cuál puerto?** Lo que no esté en esa lista se niega.

### Caso: Target, 2013

Los atacantes robaron las credenciales de un proveedor de refrigeración con acceso a un portal de la empresa. Desde ahí avanzaron por la red hasta las cajas registradoras y capturaron unos 40 millones de tarjetas. El sistema de un proveedor de aire acondicionado no debería tener un camino hasta las cajas.

## 5. Límites

Un firewall de red no ve qué hay dentro de una conexión permitida. Si dejas pasar 443, una SQL injection viaja por 443. Un **WAF** revisa contenido HTTP y ayuda, pero no reemplaza corregir la aplicación.

Tampoco detiene a quien ya está dentro de la zona. De ahí el enfoque **zero trust**: no confiar en una petición solo por venir de la red interna; comprobar identidad y permiso en cada acceso.

## ✅ Comprueba que lo entendiste

1. ¿Qué pasa si olvidas la regla `established,related` con `policy drop`?
2. Tu base de datos está en `0.0.0.0:5432` y el firewall la bloquea. ¿Qué más harías?
3. ¿Por qué filtrar la salida ayuda contra el ransomware?

[← Wi-Fi seguro](01-wifi.md) · [Siguiente: SSH y VPN →](03-ssh-y-vpn.md)
