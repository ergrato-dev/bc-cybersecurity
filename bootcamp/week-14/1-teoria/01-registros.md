# 📓 Registros

## 🎯 Objetivos

- Decidir qué registrar y qué no.
- Escribir registros que una máquina pueda leer.
- Protegerlos de quien quiera borrarlos.

## 1. Enterarse

Muchas organizaciones descubren una intrusión porque **otra persona** les avisa: un cliente, un banco, un periodista. A veces han pasado meses. Sin registros no se puede responder lo básico: qué ocurrió, desde cuándo y a quién afectó.

Por eso A09, *Security Logging and Alerting Failures*, está en el OWASP Top 10. No es una puerta de entrada: es la razón por la que nadie notó que estaba abierta.

## 2. Qué registrar

Cada evento debería responder: **quién, qué, cuándo, desde dónde, sobre qué y con qué resultado**.

| Registra | No registres |
| --- | --- |
| Inicios de sesión, con éxito y fallidos | Contraseñas, ni siquiera equivocadas |
| Accesos **negados** | Tokens de sesión y claves de API |
| Cambios de permisos y de claves | Números completos de tarjeta |
| Exportaciones y borrados masivos | Datos de salud u otros sensibles |
| Cambios de configuración | El cuerpo entero de las peticiones |
| Arranque y parada del servicio | |

Una contraseña equivocada suele ser la correcta con una letra cambiada, o la de otro servicio. En 2018, Twitter pidió a 330 millones de usuarios cambiar su clave porque las había guardado en texto claro en un registro interno.

Los registros contienen datos personales: IP, usuarios, horarios. Aplican la finalidad, el acceso restringido y el plazo de la semana 13.

## 3. Cómo escribirlos

```json
{"momento": "2026-11-20T14:03:11Z", "ip": "203.0.113.50", "usuario": "luis", "accion": "login", "resultado": "fallo"}
```

- **Estructurados**: un objeto JSON por línea se filtra sin adivinar formatos.
- **En UTC**, con el reloj sincronizado (NTP). Con horas distintas en cada servidor, no hay línea de tiempo.
- **Con un identificador de petición**, para seguirla entre servicios.
- **Escapados**: si escribes texto del usuario sin cuidado, un salto de línea le permite **inventar** entradas. JSON lo escapa por ti.

## 4. Que no se puedan borrar

Lo primero que limpia un intruso es su rastro. Si el registro está solo en el servidor atacado, confías en lo que él dejó.

![Los registros salen del servidor](../0-assets/01-registros.svg)

1. **Enviar** cada evento de inmediato a otro sistema, donde el servidor puede escribir y no borrar.
2. **Encadenar** con hashes: cada línea incluye el hash de la anterior. Cambiar una rompe todas las siguientes. No impide la alteración: la **revela**.
3. **Conservar** lo suficiente. Si una intrusión se descubre a los cuatro meses y guardas 30 días, no hay nada que mirar. Un año es un punto de partida razonable, con los últimos meses a la mano.

## 5. Los lugares

Aplicación, sistema operativo, base de datos, proxy, DNS, proveedor de nube, proveedor de identidad y CI. Un **SIEM** los reúne, los pone en el mismo formato y permite cruzarlos.

Empieza por el **proveedor de identidad** y la aplicación principal. Guardar todo sin mirarlo es caro y da una falsa tranquilidad.

## ✅ Comprueba que lo entendiste

1. ¿Por qué no registrar las contraseñas fallidas?
2. Un registro encadenado con hashes, ¿impide que lo borren completo?
3. Escribe la línea de registro para una exportación de datos de tu dominio.

[← Semana](../README.md) · [Siguiente: Detección →](02-deteccion.md)
