# 🚇 SSH y VPN

## 🎯 Objetivos

- Explicar cómo SSH autentica al servidor y al usuario.
- Endurecer un servidor SSH.
- Decir qué protege una VPN y qué no.

## 1. SSH: administrar a distancia

SSH da una terminal cifrada en otro equipo. Usa lo que ya conoces: Diffie-Hellman para acordar la clave, firmas para autenticar y cifrado autenticado para el tráfico.

Hay **dos** autenticaciones, en este orden:

![Dos autenticaciones en SSH](../0-assets/03-ssh.svg)

**1. El servidor demuestra quién es.** La primera vez verás:

```text
The authenticity of host 'servidor' can't be established.
ED25519 key fingerprint is SHA256:Xk3…
Are you sure you want to continue connecting?
```

Es el modelo «confiar la primera vez». Responder «yes» sin comparar la huella deja abierta la puerta a un intermediario. La huella se pide **por otro canal**: el panel del proveedor o la persona que administra.

Después SSH recuerda la clave en `known_hosts`. Si un día cambia, muestra una advertencia grande y se niega. Puede ser una reinstalación legítima o un ataque: **averigua antes de borrar la línea**.

**2. Tú demuestras quién eres**, con contraseña o, mejor, con una clave.

## 2. Claves en lugar de contraseñas

```bash
ssh-keygen -t ed25519 -C "portatil-ana"
ssh-copy-id usuario@servidor
```

La pública se copia en `~/.ssh/authorized_keys` del servidor. La privada se queda en tu equipo, **protegida con una frase**. Al conectarte firmas un reto: la clave nunca viaja y no hay nada que adivinar desde internet.

- Una clave por persona y por equipo. Así se revoca una sin afectar a las demás.
- `ssh-agent` evita escribir la frase cada vez. No actives el reenvío del agente (`-A`) hacia servidores en los que no confías: su administrador podría usar tu clave mientras estás conectado.
- Una clave puede vivir en una llave física: `ssh-keygen -t ed25519-sk`.

## 3. Endurecer el servidor

```text
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
AllowUsers ana luis
MaxAuthTries 3
X11Forwarding no
```

`sshd -t` revisa la sintaxis y `sshd -T` muestra la configuración **efectiva**, con los valores por defecto. Audita siempre esta última: un archivo sin la palabra `PasswordAuthentication` no significa que esté desactivada.

Cambiar el puerto 22 reduce ruido en los registros. No es una defensa.

### Caso: xz, 2024

Alguien colaboró durante más de dos años en la biblioteca de compresión `xz`, hasta ganar permisos para publicar. Entonces introdujo una puerta trasera que, en ciertas distribuciones, afectaba a `sshd`. Un ingeniero la descubrió porque sus conexiones tardaban medio segundo más. Solo alcanzó versiones de prueba. SSH estaba bien diseñado: el ataque llegó por la **cadena de suministro**, tema de la semana 12.

## 4. VPN

Una **VPN** crea un túnel cifrado entre dos puntos. Tiene dos usos que suelen confundirse:

| | Para el trabajo | Comercial |
| --- | --- | --- |
| Conecta con | La red de tu organización | Un servidor del proveedor |
| Sirve para | Llegar a servicios internos sin publicarlos | Ocultar tu tráfico a la red local y tu IP al sitio |
| Confías en | Tu organización | El proveedor, que ve a dónde vas |

Lo que una VPN **no** hace: no te vuelve anónimo si inicias sesión, no detiene phishing ni malware y no hace honesto a un sitio. Solo **traslada la confianza** de la red local al proveedor.

**WireGuard** es la opción moderna: poco código, algoritmos fijos y vigentes, y un par de claves por equipo. **IPsec** y **OpenVPN** siguen muy extendidos. PPTP está roto.

```text
[Interface]
PrivateKey = (de este equipo)
Address = 10.8.0.2/32

[Peer]
PublicKey = (del servidor)
Endpoint = vpn.example:51820
AllowedIPs = 10.8.0.0/24
```

`AllowedIPs` decide qué tráfico entra al túnel. Con `0.0.0.0/0, ::/0` va todo; con una red concreta, solo lo interno.

### Las VPN también se atacan

Los concentradores de VPN están expuestos a internet por definición, y sus fallas han sido la puerta de muchos ataques de ransomware. En **Colonial Pipeline**, 2021, bastó una contraseña filtrada de una cuenta de VPN en desuso y **sin MFA**. La empresa detuvo durante días el principal oleoducto de combustibles de la costa este de Estados Unidos.

Mantén el equipo actualizado, exige MFA, retira cuentas que no se usan y limita a qué se llega desde la VPN.

## ✅ Comprueba que lo entendiste

1. SSH avisa que la clave del servidor cambió. ¿Qué haces antes de continuar?
2. ¿Por qué no basta leer `sshd_config` para auditar?
3. Alguien dice: «uso VPN, así que puedo abrir cualquier enlace». Corrígelo.

[← Firewalls y segmentación](02-firewalls-y-segmentacion.md) · [Siguiente: DNS seguro →](04-dns-seguro.md)
