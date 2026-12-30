# ⚛️ Ejercicio 03: Poscuántica en la terminal

**Tiempo**: 75 minutos · **Herramienta**: `openssl` 3.5

Usas los algoritmos nuevos con herramientas comunes y mides lo que cuestan.

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p /tmp/pq && cd /tmp/pq
```

## Paso 1: Encapsula una clave

Ana genera su par ML-KEM. Luis encapsula con la pública y Ana desencapsula:

```bash
openssl genpkey -algorithm ML-KEM-768 -out ana.key
openssl pkey -in ana.key -pubout -out ana.pub
openssl pkeyutl -encap -pubin -inkey ana.pub -out cifrado.bin -secret luis.bin
openssl pkeyutl -decap -inkey ana.key -in cifrado.bin -secret ana.bin
cmp luis.bin ana.bin && echo "mismo secreto"
wc -c cifrado.bin luis.bin
```

**Responde**: ¿qué viajó de Luis a Ana? ¿Eligió Luis el secreto, o lo obtuvo? ¿Para qué se usaría después?

## Paso 2: Altera el cifrado

Predice qué pasará: ¿un error?

```bash
python -c "
data = bytearray(open('cifrado.bin', 'rb').read())
data[0] ^= 1
open('alterado.bin', 'wb').write(data)"
openssl pkeyutl -decap -inkey ana.key -in alterado.bin -secret otro.bin; echo "código: $?"
cmp luis.bin otro.bin
```

**Responde**: no hay error, y el secreto es otro. ¿Cómo descubrirán Ana y Luis que algo falló? ¿Qué aprendería un atacante si el programa le avisara?

## Paso 3: Firma

```bash
printf 'Acta 14: se aprueba la compra' > acta.txt
for alg in ED25519 ML-DSA-65 SLH-DSA-SHA2-128s; do
  openssl genpkey -algorithm $alg -out $alg.key
  openssl pkey -in $alg.key -pubout -outform DER -out $alg.pub
  openssl pkeyutl -sign -inkey $alg.key -rawin -in acta.txt -out $alg.sig
  openssl pkeyutl -verify -pubin -keyform DER -inkey $alg.pub -rawin -in acta.txt -sigfile $alg.sig
done
wc -c *.pub *.sig
```

Los archivos `.pub` incluyen unos pocos bytes de formato.

**Responde**: completa la tabla. ¿En cuál caso aceptarías una firma tan grande como la de SLH-DSA?

| Algoritmo | Clave pública | Firma | ¿Resiste a Shor? |
| --- | ---: | ---: | :---: |
| Ed25519 | | | |
| ML-DSA-65 | | | |
| SLH-DSA-128s | | | |

## Paso 4: Velocidad

```bash
openssl speed -seconds 1 ed25519 ML-DSA-65 X25519 ML-KEM-768 2>/dev/null | tail -12
```

**Responde**: ¿el problema de ML-KEM es la velocidad o el tamaño? Apóyate en tus números.

## Paso 5: Tres años contra treinta

Aplica la desigualdad de Mosca suponiendo que la máquina llega en 12 años y que migrar toma 4:

| Dato | Años en secreto | ¿Ya es tarde? |
| --- | ---: | :---: |
| Código de un solo uso | 0 | |
| Historia clínica | 60 | |
| Precio de una oferta antes de publicarse | 1 | |
| Datos biométricos | 80 | |
| Un dato de tu dominio: ____ | | |

**Responde**: cambia el supuesto a 25 años. ¿Qué filas cambian? ¿Qué haces si nadie puede decirte el número correcto?

## ✅ Al terminar

- [ ] Ana y Luis obtuvieron el mismo secreto
- [ ] Tabla de tamaños con mis mediciones
- [ ] Prioricé con un dato de mi dominio

[← Verificar de verdad](../02-verificar-de-verdad/README.md) · [Proyecto →](../../3-proyecto/README.md)
