# ⚔️ Ataques a hashes de contraseñas

## 🎯 Objetivos

- Explicar cómo se recupera una contraseña a partir de su hash.
- Describir una rainbow table y por qué la sal la inutiliza.
- Distinguir qué resuelve la sal y qué no.

## 1. El escenario

Alguien copió la tabla de usuarios. No tiene contraseñas, tiene hashes. No puede revertirlos, pero puede **adivinar**: calcula el hash de una candidata y compara.

```text
candidata "dragon" → SHA-256 → ¿está en la tabla robada?
```

Todo ocurre en su equipo. No hay límite de intentos ni alertas. Y la rapidez de SHA-256, una virtud para revisar archivos, ahora le sirve al atacante: una tarjeta gráfica prueba miles de millones por segundo.

## 2. Cómo se eligen las candidatas

| Técnica | Idea |
| --- | --- |
| Diccionario | Claves de filtraciones anteriores |
| Reglas | Variaciones: `dragon` → `Dragon1!`, `dr4g0n` |
| Máscara | Patrones: mayúscula, minúsculas y año |
| Fuerza bruta | Todas las combinaciones; solo sirve para claves cortas |

Las reglas explican por qué agregar «1!» no ayuda: esa costumbre es una regla más.

## 3. Calcular una sola vez: rainbow tables

Si todos los sitios usan SHA-256 simple, el atacante puede precalcular hashes una vez y reutilizarlos siempre. El problema es el espacio: guardar cada par ocupa demasiado.

Una **rainbow table** ahorra espacio a cambio de tiempo:

1. Toma una clave y calcula su hash.
2. Aplica una **función de reducción**, que convierte ese hash en otra clave candidata. No es revertir: solo produce otra clave cualquiera.
3. Repite miles de veces. Se forma una cadena.
4. Guarda **solo el inicio y el final** de la cadena.

Para atacar un hash, aplica reducción y hash hasta llegar a un final conocido. Entonces reconstruye esa cadena desde su inicio y encuentra la clave en el camino. Usa una reducción distinta en cada columna, para que las cadenas no se fusionen: de esos «colores» viene el nombre.

![Tabla precalculada contra sal](../0-assets/02-rainbow-y-sal.svg)

## 4. La sal

Una **sal** es un valor aleatorio, distinto para cada usuario, que se mezcla con la contraseña. Se guarda junto al hash y **no es secreta**.

```text
ana   sal=9f3a…  hash(9f3a… + "dragon") = 71c0…
luis  sal=02bd…  hash(02bd… + "dragon") = e84f…
```

| Problema | ¿Lo resuelve la sal? |
| --- | --- |
| Rainbow tables | ✅ Haría falta una tabla por cada sal |
| Ver quiénes comparten clave | ✅ Misma clave, hashes distintos |
| Atacar a todos los usuarios a la vez | ✅ Cada candidata se prueba por separado con cada sal |
| Adivinar la clave débil de **un** usuario | ❌ La sal está a la vista |

La última fila es decisiva: la sal obliga a trabajar usuario por usuario, pero no hace más lento cada intento. Para eso se necesita un hash **lento a propósito**, el tema siguiente.

Errores frecuentes: usar la misma sal para todos, usar el nombre de usuario como sal, o una sal de pocos bytes. Lo correcto son 16 bytes de un generador criptográfico, como `secrets.token_bytes(16)`.

### Caso: LinkedIn, 2012

Se filtraron hashes SHA-1 **sin sal**. En pocos días se había recuperado una gran parte. En 2016 se supo que el robo abarcaba más de 100 millones de cuentas. Como muchas personas reutilizaban claves, esos pares alimentaron ataques de credential stuffing contra otros sitios durante años.

### Caso: Adobe, 2013

No usó hash, sino **cifrado** con una misma clave y en un modo que daba resultados iguales a claves iguales. Además guardó las pistas en texto claro. Bastaba agrupar los valores idénticos y leer las pistas de todos para deducir la clave. Verás ese modo, ECB, en la semana 05.

## 5. Cuándo esto es legal

Recuperar contraseñas es una técnica de auditoría legítima **con autorización escrita del dueño del sistema**. En esta semana trabajas solo con hashes que tú mismo generas. Poseer o probar bases filtradas de otras personas no es una práctica: son datos personales robados.

## ✅ Comprueba que lo entendiste

1. ¿Por qué la sal puede guardarse sin cifrar?
2. Dos usuarios tienen el mismo hash. ¿Qué sabes del sistema?
3. ¿Por qué usar el correo como sal es peor que un valor aleatorio?

[← Funciones hash](01-funciones-hash.md) · [Siguiente: Guardar contraseñas →](03-guardar-contrasenas.md)
