# 🔑 Ejercicio 02: SSH

**Tiempo**: 75 minutos · **Herramientas**: `ssh`, `ssh-keygen`, `sshd`

Montas un servidor SSH dentro del contenedor, entras con una clave y ves qué pasa cuando cambia la identidad del servidor.

> Necesitas la imagen con SSH. Si es la primera vez en esta semana: `docker compose -f labs/compose.yaml build`

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p ~/servidor && cd ~
```

## Paso 1: Levanta el servidor

```bash
ssh-keygen -q -t ed25519 -N "" -f ~/servidor/host_key
cat > ~/servidor/sshd_config <<EOF
Port 2222
HostKey $HOME/servidor/host_key
PidFile $HOME/servidor/sshd.pid
UsePAM no
EOF
/usr/sbin/sshd -f ~/servidor/sshd_config -E ~/servidor/log
ssh-keygen -lf ~/servidor/host_key.pub
```

La última línea es la **huella** del servidor. Cópiala: la recibiste por un canal confiable.

## Paso 2: La primera conexión

```bash
ssh -p 2222 aprendiz@localhost
```

Compara la huella que muestra con la tuya antes de escribir `yes`. Pedirá una contraseña que no existe: presiona Ctrl+C.

```bash
cat ~/.ssh/known_hosts
```

**Responde**: ¿qué guardó tu cliente y para qué?

## Paso 3: Entra con una clave

Escribe una frase cuando te la pida:

```bash
ssh-keygen -t ed25519 -C "practica" -f ~/.ssh/id_ed25519
```

```bash
cat ~/.ssh/id_ed25519.pub >> ~/.ssh/authorized_keys
ssh -p 2222 aprendiz@localhost 'echo dentro; whoami'
```

**Responde**: ¿la frase viajó al servidor? ¿De qué protege entonces?

## Paso 4: Permisos

```bash
chmod 666 ~/.ssh/authorized_keys
ssh -o BatchMode=yes -o IdentitiesOnly=yes -p 2222 aprendiz@localhost whoami
tail -3 ~/servidor/log
chmod 600 ~/.ssh/authorized_keys
```

**Responde**: ¿qué dice el registro? ¿Qué podría hacer otro usuario del servidor si SSH aceptara ese archivo?

## Paso 5: El servidor cambia de identidad

Simula una reinstalación o un impostor:

```bash
kill "$(cat ~/servidor/sshd.pid)"
rm ~/servidor/host_key ~/servidor/host_key.pub
ssh-keygen -q -t ed25519 -N "" -f ~/servidor/host_key
/usr/sbin/sshd -f ~/servidor/sshd_config -E ~/servidor/log
ssh -p 2222 aprendiz@localhost whoami
```

**Responde**: ¿se conectó? Muchos tutoriales dicen «ejecuta `ssh-keygen -R` y listo». ¿Qué falta en ese consejo?

## Paso 6: La configuración efectiva

Predice si el servidor admite contraseñas. El archivo no lo menciona.

```bash
/usr/sbin/sshd -T -f ~/servidor/sshd_config | grep -E '^(passwordauthentication|permitrootlogin|maxauthtries|x11forwarding)'
```

Agrega al archivo las líneas necesarias para prohibir contraseñas y root, y vuelve a consultar.

**Responde**: `permitrootlogin without-password` parece prohibir algo. ¿Qué permite?

Mira también el intercambio de claves:

```bash
/usr/sbin/sshd -T -f ~/servidor/sshd_config | grep '^kexalgorithms'
```

El primero de la lista, `mlkem768x25519-sha256`, combina una curva con un método resistente a computadores cuánticos. Lo estudiarás en la semana 08.

## ✅ Al terminar

- [ ] Comparé la huella antes de aceptar
- [ ] Entré con una clave protegida por frase
- [ ] Explico qué hacer ante una advertencia de identidad

[← WPA2 sin conexión](../01-wpa2/README.md) · [Siguiente: Firewall →](../03-firewall/README.md)
