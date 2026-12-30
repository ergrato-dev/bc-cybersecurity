# 📖 Glosario - Semana 04

**Hashing**

### Argon2id

Función de hash para contraseñas con costo ajustable en memoria y tiempo (RFC 9106).

### Ataque de diccionario

Probar una lista de claves probables, con variaciones.

### Codificación

Representar datos en otro formato, como Base64. No protege nada.

### Colisión

Dos entradas distintas con el mismo hash.

### Efecto avalancha

Un cambio mínimo en la entrada altera cerca de la mitad de los bits del hash.

### Extensión de longitud

Ataque que agrega contenido a un mensaje autenticado con `SHA256(clave + mensaje)`.

### Función de reducción

En una rainbow table, convierte un hash en otra clave candidata.

### Hash

Resumen de tamaño fijo que no se puede revertir.

### HMAC

Código que autentica un mensaje con un hash y una clave secreta (RFC 2104).

### Integridad

Garantía de que los datos no cambiaron sin autorización.

### Manifiesto

Lista de archivos con sus huellas.

### Paradoja del cumpleaños

Hallar cualquier pareja que coincida es mucho más fácil que hallar una coincidencia concreta.

### Pepper

Secreto común a todas las contraseñas, guardado fuera de la base de datos.

### Preimagen

Entrada que produce un hash dado.

### Rainbow table

Tabla precalculada que cambia espacio por tiempo mediante cadenas.

### Rehash

Recalcular un hash con parámetros más costosos.

### Repetición (replay)

Reenviar un mensaje auténtico capturado antes.

### Sal

Valor aleatorio, distinto por usuario, que se mezcla con la contraseña. No es secreta.

### SHA-256

Función hash vigente de 256 bits, rápida. No sirve sola para contraseñas.

### Tiempo constante

Comparación que tarda lo mismo sin importar dónde está la diferencia.

[← Volver a la semana](../README.md)
