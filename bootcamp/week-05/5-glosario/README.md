# 📖 Glosario - Semana 05

**Cifrado simétrico**

### AEAD

Cifrado que además autentica el contenido y unos datos asociados.

### AES

Cifrador de bloque estándar (FIPS 197): bloques de 16 bytes y claves de 128, 192 o 256 bits.

### Borrado criptográfico

Hacer irrecuperables unos datos cifrados al destruir su clave.

### ChaCha20-Poly1305

AEAD rápido en equipos sin instrucciones para AES.

### Cifrado de sobre

Cifrar los datos con una DEK y la DEK con una KEK.

### Cifrado simétrico

Usa la misma clave para cifrar y descifrar.

### Datos asociados (AAD)

Información visible que el cifrado autentica pero no oculta.

### DEK

Clave aleatoria que cifra los datos.

### ECB

Modo que cifra cada bloque por separado y conserva los patrones.

### Etiqueta de autenticación

Valor que permite detectar cualquier cambio en el cifrado.

### GCM

Modo autenticado basado en contador; exige nonces únicos.

### IV

Valor inicial que hace distinto cada cifrado, por ejemplo en CBC.

### KDF

Función que deriva una clave a partir de una contraseña u otro secreto.

### KEK

Clave que cifra otras claves.

### Kerckhoffs, principio de

Un sistema debe ser seguro aunque se conozca todo salvo la clave.

### LUKS

Formato de cifrado de disco en Linux, con varias ranuras de clave.

### Nonce

Número que se usa una sola vez con cada clave.

### Regla 3-2-1

Tres copias, en dos medios, una fuera del lugar.

### Rotación

Reemplazar una clave de forma periódica o ante una sospecha.

### XOR

Operación que da 1 si los bits son distintos; aplicarla dos veces devuelve el original.

[← Volver a la semana](../README.md)
