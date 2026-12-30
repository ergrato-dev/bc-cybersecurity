# 📦 Ejercicio 01: Contenedores

**Tiempo**: 80 minutos · **Archivos**: `inseguro.Dockerfile`, `seguro.Dockerfile`

Quitas permisos a un contenedor uno por uno y recuperas una clave «borrada» de una imagen.

> Esta vez trabajas **en tu terminal**, no dentro del laboratorio, porque vas a usar Docker. Necesitas la imagen `bc-cybersecurity-lab:1.2.0`, que ya construiste.

```bash
cd bootcamp/week-15/2-ejercicios/01-contenedores
IMG=bc-cybersecurity-lab:1.2.0
```

## Paso 1: El mismo núcleo

```bash
uname -r
docker run --rm $IMG uname -r
docker run --rm $IMG bash -c 'ls /proc | grep -c "^[0-9]"'
```

**Responde**: ¿qué comparten el servidor y el contenedor? ¿Qué no ve el contenedor?

## Paso 2: ¿Quién soy y qué puedo?

```bash
caps() { docker run --rm "$@" $IMG bash -c 'id -un; grep CapEff /proc/self/status'; }
caps
caps --user aprendiz
caps --cap-drop ALL
caps --privileged
```

`CapEff` es un mapa de bits en hexadecimal: cada bit encendido es un permiso especial.

**Responde**: ¿con qué usuario corre la imagen si no dices nada? Ordena los cuatro casos de menor a mayor poder. ¿Por qué root con `--cap-drop ALL` sigue siendo peor que un usuario común?

## Paso 3: Solo lectura, sin red, con límites

Predice cuál de estas órdenes falla y por qué:

```bash
docker run --rm --user 0 $IMG bash -c 'echo malo > /usr/local/bin/ls2 && echo escribió'
docker run --rm --user 0 --read-only $IMG bash -c 'echo malo > /usr/local/bin/ls2 && echo escribió'
docker run --rm --read-only --tmpfs /tmp $IMG bash -c 'echo dato > /tmp/x && echo escribió'
docker run --rm --network none $IMG curl -sS -m 3 https://example.com
docker run --rm --memory 64m --memory-swap 64m $IMG python -c 'x = bytearray(200_000_000); print("cupo")'; echo "salida $?"
```

**Responde**: ¿qué paso de un ataque estorba cada opción? ¿Qué significa la salida 137?

## Paso 4: La clave borrada

```bash
echo 'CLAVE-INVENTADA-9f3a' > clave.txt
docker build -q -t ej15:inseguro -f inseguro.Dockerfile .
docker run --rm ej15:inseguro ls -la /tmp/app
```

No está. Mira la historia y busca en las capas:

```bash
docker history --format '{{.CreatedBy}}' ej15:inseguro | head -3
mkdir -p capas && docker save ej15:inseguro | tar -x -C capas
for layer in $(find capas -type f -size -200k); do tar -xOf "$layer" tmp/app/clave.txt 2>/dev/null; done
```

**Responde**: ¿quién puede hacer esto con una imagen publicada? ¿Qué debe hacer primero la dueña de la clave?

## Paso 5: Sin rastro

Escribe `seguro.Dockerfile` para que ejecute `wc -c` sobre el secreto montado:

```bash
docker build -q -t ej15:seguro --secret id=clave,src=clave.txt -f seguro.Dockerfile .
rm -rf capas && mkdir capas && docker save ej15:seguro | tar -x -C capas
grep -rl 'CLAVE-INVENTADA' capas || echo "sin rastro"
for layer in $(find capas -type f -size -200k); do tar -xOf "$layer" run/secrets/clave 2>/dev/null; done
```

## Paso 6: El conector de Docker

**No lo ejecutes.** Lee esta línea, que aparece en muchos tutoriales:

```text
docker run -v /var/run/docker.sock:/var/run/docker.sock panel-de-monitoreo
```

**Responde**: con ese archivo, el panel puede pedirle a Docker que cree **otro** contenedor. ¿Con qué opciones de la teoría lo crearía un atacante para leer todo el servidor?

## Paso 7: Limpiar

```bash
docker rmi ej15:inseguro ej15:seguro; rm -rf capas clave.txt
```

## ✅ Al terminar

- [ ] Recuperé la clave borrada de una capa
- [ ] La imagen segura no la contiene
- [ ] Explico qué estorba cada opción del paso 3

[← Teoría](../../1-teoria/04-llm.md) · [Siguiente: Permisos →](../02-permisos/README.md)
