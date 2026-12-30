# 💉 Inyección SQL

## 🎯 Objetivos

- Explicar por qué ocurre una inyección, más allá de SQL.
- Reconocer código vulnerable y corregirlo con parámetros.
- Reducir el daño con mínimo privilegio.

## 1. Datos que se vuelven instrucciones

Este código busca un producto:

```python
cursor.execute(f"SELECT nombre, precio FROM productos WHERE nombre = '{texto}'")
```

Con `café` funciona. Con `' OR '1'='1` la consulta queda así:

```sql
SELECT nombre, precio FROM productos WHERE nombre = '' OR '1'='1'
```

La condición siempre se cumple y devuelve todo. La base no tiene forma de saber qué parte escribió la programadora y cuál un visitante: recibió **un solo texto**.

![El dato rompe la frontera](../0-assets/01-frontera.svg)

Esa es la esencia de toda **inyección**: mezclar en un mismo canal instrucciones y datos no confiables. Cambia el intérprete y cambia el nombre:

| Intérprete | Inyección |
| --- | --- |
| Base de datos | SQL, NoSQL |
| Navegador | XSS |
| Terminal | De comandos |
| Modelo de lenguaje | De instrucciones (*prompt injection*) |

## 2. Qué se consigue

- **Saltar un inicio de sesión**: usuario `admin' --`. Los dos guiones comentan el resto y la clave no se revisa.
- **Leer otras tablas**: `' UNION SELECT nombre, clave FROM usuarios --` agrega filas de otra tabla al resultado.
- **Modificar o borrar datos**, si el usuario de la base tiene permiso.
- **A ciegas**: aunque no se muestren resultados, se deduce información por diferencias en la respuesta o por el tiempo que tarda.

### Caso: MOVEit, 2023

Una inyección SQL en este programa de transferencia de archivos permitió a un grupo criminal robar datos de más de 2.000 organizaciones y decenas de millones de personas. La inyección SQL se conoce **desde 1998** y tiene solución completa. Sigue ocurriendo porque basta una consulta mal escrita.

## 3. La solución: parámetros

```python
cursor.execute("SELECT nombre, precio FROM productos WHERE nombre = %s", (texto,))
```

La instrucción y el dato viajan **separados**. La base analiza la consulta antes de conocer el valor, y el valor nunca se interpreta como SQL. Buscar `' OR '1'='1` solo busca un producto con ese extraño nombre.

Atención a la diferencia: `%s` con una **coma** es un parámetro. Con `%`, `+`, `.format()` o una f-string es texto pegado.

### Lo que no se puede parametrizar

Nombres de tabla, de columna y `ASC` o `DESC` no admiten parámetros. Se usa una **lista cerrada**:

```python
COLUMNS = {"nombre": "nombre", "precio": "precio"}
column = COLUMNS.get(request.args.get("orden"), "nombre")
```

El visitante elige **entre opciones tuyas**. Su texto nunca llega a la consulta.

### Lo que no es solución

- **Quitar comillas o palabras prohibidas**: siempre hay otra forma de escribirlo, y rompe datos legítimos como «D'Angelo».
- **Validar en el navegador**: el atacante no usa tu formulario.
- **Usar un ORM y olvidarse**: protege mientras no uses sus funciones de SQL directo con texto pegado.

## 4. Que el daño sea menor

Si una consulta se escapa, importa **con qué usuario** se conecta la aplicación:

- Un usuario propio, no `postgres`, con permisos solo sobre lo que usa.
- La página pública de productos no necesita leer la tabla de usuarios.
- Mensajes de error genéricos al visitante y detalle solo en el registro. Un error de SQL en pantalla le enseña tu esquema al atacante.

## ✅ Comprueba que lo entendiste

1. ¿Qué tienen en común una inyección SQL y una de comandos?
2. ¿Por qué los parámetros no dependen de detectar textos peligrosos?
3. Tu consulta ordena por una columna que elige el usuario. ¿Qué haces?

[← Semana](../README.md) · [Siguiente: XSS →](02-xss.md)
