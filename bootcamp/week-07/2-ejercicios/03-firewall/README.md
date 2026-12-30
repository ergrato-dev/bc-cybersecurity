# 🧱 Ejercicio 03: Firewall

**Tiempo**: 75 minutos · **Archivo**: `reglas.nft`

Proteges un servidor conectado a dos redes: la oficina y los invitados.

Desde la raíz del repositorio:

```bash
docker compose -f labs/red.compose.yaml up -d servidor
```

El servidor tiene la dirección `172.28.10.10` en la oficina y `172.28.20.10` en invitados. Escucha en cinco puertos: 22 (SSH), 80 y 443 (web), 5432 (base de datos) y 8080 (administración). Son servicios falsos que solo responden su nombre.

## Paso 1: Mira desde cada red

```bash
docker compose -f labs/red.compose.yaml run --rm invitado bash -c \
  'for p in 22 80 443 5432 8080; do echo "$p: $(nc -w2 servidor $p </dev/null)"; done'
```

Repite con `oficina` en lugar de `invitado`.

**Responde**: ¿a qué llega una visita? ¿Cuál es el peor de esos accesos?

## Paso 2: La política, antes que las reglas

Completa con «sí» o «no»:

| Puerto | Oficina | Invitados | Motivo |
| --- | :---: | :---: | --- |
| 22 SSH | | | |
| 80, 443 web | | | |
| 5432 base de datos | | | |
| 8080 administración | | | |

Para este ejercicio: la web es para todos; SSH y la base de datos, solo para la oficina; la administración, para nadie desde la red.

## Paso 3: Carga reglas ajenas

Lee `reglas.nft` y cárgalas:

```bash
docker compose -f labs/red.compose.yaml exec servidor nft -f 2-ejercicios/03-firewall/reglas.nft
```

Repite la prueba del paso 1 desde ambas redes.

**Responde**: ¿qué cambió? Usa los contadores para explicar por qué:

```bash
docker compose -f labs/red.compose.yaml exec servidor nft list ruleset
```

## Paso 4: Corrige

1. Un error hace que lo no mencionado pase. Corrígelo.
2. Otro deja entrar a los invitados a la base de datos. Observa la máscara de red.

Vuelve a cargar y prueba desde ambas redes hasta cumplir tu tabla. El servidor lee el archivo que editas en tu equipo.

## Paso 5: Las respuestas

Con la política en `drop`, el propio servidor intenta conectarse a un equipo de la oficina. En una terminal:

```bash
docker compose -f labs/red.compose.yaml run --rm --name pc-oficina oficina bash -c 'while true; do echo hola | nc -lNp 9000; done'
```

En otra:

```bash
docker compose -f labs/red.compose.yaml exec servidor nc -w3 pc-oficina 9000; echo "código: $?"
```

No responde. Agrega al comienzo de la cadena:

```text
ct state established,related accept
```

Carga las reglas y repite. Cierra la primera terminal con Ctrl+C.

**Responde**: ¿qué paquete se perdía? ¿Por qué esta regla no abre el servidor a conexiones nuevas?

## Paso 6: Apaga

```bash
docker compose -f labs/red.compose.yaml down
```

**Responde**: las reglas desaparecieron con el contenedor. En un servidor real, ¿qué harías para que sobrevivan a un reinicio, y cómo evitarías quedarte sin acceso al probarlas?

## ✅ Al terminar

- [ ] Las pruebas desde ambas redes cumplen la tabla
- [ ] Encontré los dos errores con ayuda de los contadores
- [ ] Explico la regla de conexiones establecidas

[← SSH](../02-ssh/README.md) · [Proyecto →](../../3-proyecto/README.md)
