# ⚛️ La amenaza cuántica y ML-KEM

## 🎯 Objetivos

- Explicar qué algoritmos rompe un computador cuántico y cuáles no.
- Describir «capturar hoy, descifrar mañana».
- Reconocer ML-KEM, ML-DSA y SLH-DSA y para qué sirve cada uno.

## 1. Qué cambia

Un computador cuántico no es «uno más rápido». Resuelve bien **ciertos** problemas. Dos algoritmos importan aquí:

| Algoritmo | Efecto | Afecta a |
| --- | --- | --- |
| Shor | Factoriza y calcula logaritmos discretos con eficiencia | RSA, Diffie-Hellman, curvas elípticas: **rotos** |
| Grover | Acelera la búsqueda por fuerza bruta | AES y SHA: debilitados, no rotos |

Contra Grover basta el margen: AES-256 y SHA-256 siguen siendo adecuados. Contra Shor no sirve alargar la clave: hay que **cambiar de algoritmo**.

Hoy no existe una máquina capaz de romper RSA-2048. No se sabe cuándo la habrá, ni si la habrá pronto. ¿Por qué actuar ya?

## 2. Capturar hoy, descifrar mañana

Alguien puede **grabar** hoy tráfico cifrado y guardarlo hasta tener con qué abrirlo. El secreto hacia adelante no ayuda: Shor ataca el propio Diffie-Hellman grabado.

Lo que importa es cuánto tiempo debe seguir en secreto el dato. La **desigualdad de Mosca** lo resume:

```text
años que el dato debe ser secreto + años que tardas en migrar > años hasta la máquina
→ ya vas tarde
```

![Desigualdad de Mosca](../0-assets/03-mosca.svg)

Una historia clínica debe ser secreta toda la vida. El código de un solo uso de hace un minuto, no.

**Las firmas son distintas.** Nadie falsifica hoy con una máquina futura una conexión que ya terminó. Por eso la prioridad es el **acuerdo de claves**. Hay una excepción: firmas que deben valer décadas, como la raíz que verifica el arranque de un vehículo o un medidor.

## 3. Los nuevos estándares

NIST organizó un concurso público de ocho años y publicó en agosto de 2024:

| Estándar | Nombre | Reemplaza a | Base |
| --- | --- | --- | --- |
| FIPS 203 | **ML-KEM** (Kyber) | Diffie-Hellman, cifrado RSA | Retículos |
| FIPS 204 | **ML-DSA** (Dilithium) | Firmas RSA, ECDSA, Ed25519 | Retículos |
| FIPS 205 | **SLH-DSA** (SPHINCS+) | Firmas, como alternativa conservadora | Solo hash |

En 2025 eligió además **HQC**, basado en códigos, como respaldo de ML-KEM por si apareciera una debilidad en los retículos.

No necesitas un computador cuántico para usarlos: son programas comunes en equipos comunes. No los confundas con la **distribución cuántica de claves**, que usa hardware especial y resuelve otro problema.

### Un KEM no es Diffie-Hellman

En un **mecanismo de encapsulación de clave** solo una parte tiene un par:

1. El cliente genera un par y envía la pública.
2. El servidor **encapsula**: obtiene un secreto y un texto cifrado que lo contiene.
3. El cliente **desencapsula** con su privada y obtiene el mismo secreto.

## 4. El precio: tamaño

| | Clave pública | Cifrado o firma |
| --- | ---: | ---: |
| X25519 | 32 bytes | 32 bytes |
| ML-KEM-768 | 1.184 bytes | 1.088 bytes |
| Ed25519 | 32 bytes | 64 bytes |
| ML-DSA-65 | 1.952 bytes | 3.309 bytes |

En velocidad, ML-KEM es comparable o mejor. Lo que pesa es el tamaño: el primer mensaje de TLS ya no cabe en un paquete, y algunos equipos de red viejos fallan. En certificados, con varias firmas por conexión, el costo es mayor. Por eso el acuerdo de claves migró primero.

## 5. Híbrido: por si acaso

Los algoritmos nuevos llevan menos años de análisis. SIKE, un candidato avanzado, **se rompió en 2022 con un computador portátil** en cerca de una hora. Por eso se combinan:

```text
X25519MLKEM768 = X25519 + ML-KEM-768
```

La clave final depende de **ambos** secretos. Para romperla hay que romper los dos. Los navegadores principales ya lo usan por defecto, igual que OpenSSH, como viste en la semana 07. Probablemente lo estás usando ahora.

## ✅ Comprueba que lo entendiste

1. ¿Por qué no basta pasar a RSA de 16.384 bits?
2. ¿Qué se migra primero, el acuerdo de claves o las firmas? ¿Por qué?
3. Un producto ofrece «cifrado cuántico». ¿Qué le preguntarías?

[← HTTPS en producción](02-https-en-produccion.md) · [Siguiente: Planear la migración →](04-planear-la-migracion.md)
