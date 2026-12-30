# 🔑 Claves públicas y RSA

## 🎯 Objetivos

- Explicar qué problema resuelve el cifrado asimétrico.
- Decidir qué clave se usa para cifrar y cuál para firmar.
- Seguir RSA con números pequeños y reconocer sus usos seguros.

## 1. El problema que quedó abierto

En la semana 05, la misma clave cifraba y descifraba. Para hablar con una tienda en línea necesitarías haber acordado antes una clave por un canal seguro. Con mil personas que se comunican entre sí harían falta casi 500.000 claves.

En el **cifrado asimétrico**, cada quien tiene un par:

- **Clave pública**: se reparte sin cuidado de que la vean.
- **Clave privada**: nunca sale de su dueño.

Lo que hace una solo lo deshace la otra. Y conocer la pública no permite calcular la privada en un tiempo útil.

## 2. Dos usos, dos direcciones

| Quiero | Uso la clave | Comprueba o abre |
| --- | --- | --- |
| Que solo Ana lea | **Pública de Ana** | Ana, con su privada |
| Demostrar que lo escribí yo | **Privada mía** | Cualquiera, con mi pública |

![Dos direcciones de un par de claves](../0-assets/01-dos-usos.svg)

Una regla para no confundirse: **la clave privada hace lo que solo el dueño debe poder hacer**. Leer lo que le envían y firmar en su nombre.

## 3. RSA con números pequeños

RSA, de 1977, se apoya en una asimetría: multiplicar dos primos es fácil y separar el resultado es muy difícil si son enormes.

1. Elige dos primos: `p = 61`, `q = 53`.
2. Multiplica: `n = 3233`. Es pública.
3. Calcula `φ = (p-1)(q-1) = 3120`. Es secreta.
4. Elige `e = 17`, sin factores comunes con φ. Es pública.
5. Halla `d = 2753`, tal que `e × d` deje residuo 1 al dividir por φ. Es la clave privada.

```text
cifrar     65^17   mod 3233 = 2790
descifrar  2790^2753 mod 3233 = 65
```

Quien logre factorizar 3233 obtiene φ y luego `d`. Aquí toma un instante. Con un `n` de 3072 bits, no hay método conocido que lo logre con computadores actuales.

### Lo que falta para que sea seguro

El RSA de la tabla se llama «de libro» y **no debe usarse**: el mismo mensaje da siempre el mismo resultado, así que se puede adivinar y comparar. En la práctica se agrega un relleno aleatorio: **OAEP** para cifrar y **PSS** para firmar. Lo hace la biblioteca, si eliges la opción correcta.

## 4. Es lento: por eso se combina

RSA es miles de veces más lento que AES y solo admite mensajes cortos. El **cifrado híbrido** toma lo mejor de ambos:

1. Genera una clave AES aleatoria.
2. Cifra los datos con ella.
3. Cifra la clave AES con la clave pública del destinatario.

Es el cifrado de sobre de la semana 05, con una clave pública como KEK. Así funcionan GPG y el correo cifrado.

## 5. Curvas elípticas

Otra familia, basada en un problema distinto, logra lo mismo con claves mucho más cortas.

| Seguridad aproximada | RSA | Curva elíptica |
| --- | ---: | ---: |
| 112 bits | 2048 | 224 |
| 128 bits | 3072 | 256 |
| 192 bits | 7680 | 384 |

Para sistemas nuevos, lo habitual es **Ed25519** para firmar y **X25519** para acordar claves. RSA sigue vigente por compatibilidad: usa 3072 bits o más si eliges tú.

Un computador cuántico suficientemente grande rompería **ambas** familias. No existe hoy, y ya hay reemplazos estandarizados. Los verás en la semana 08.

### Caso: claves compartidas sin saberlo, 2012

Dos grupos de investigación recolectaron millones de claves RSA públicas de internet. Muchos dispositivos, como routers, las generaron recién encendidos, con poca aleatoriedad, y algunos **repitieron un primo**. Si dos valores `n` comparten un factor, el máximo común divisor lo revela al instante. Se obtuvieron miles de claves privadas sin atacar RSA: falló el azar.

## ✅ Comprueba que lo entendiste

1. Recibes un archivo cifrado con tu clave pública. ¿Sabes quién lo envió?
2. ¿Por qué no se cifra un video directamente con RSA?
3. ¿Qué tuvieron en común el caso de 2012 y la función `random` de la semana 05?

[← Semana](../README.md) · [Siguiente: Diffie-Hellman →](02-diffie-hellman.md)
