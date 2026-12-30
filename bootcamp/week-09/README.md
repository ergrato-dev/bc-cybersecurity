# 💉 Semana 09: Seguridad de software I

![Un dato pegado a una consulta se ejecuta; un parámetro, no](0-assets/01-frontera.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar una inyección como mezcla de datos e instrucciones
- Corregir inyección SQL con parámetros y listas cerradas
- Corregir XSS según el contexto y agregar CSP
- Detener CSRF con métodos correctos, SameSite y tokens
- Encontrar fallas siguiendo un dato y dejar pruebas que las detecten

## 📚 Requisitos previos

- [Semana 04](../week-04/README.md): hash de contraseñas
- [Semana 08](../week-08/README.md): HTTPS y cookies
- SQL básico, HTML y nociones de Flask o de otro marco web
- [Laboratorio web](../../labs/README.md): Docker con Flask y PostgreSQL

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Inyección SQL](1-teoria/01-inyeccion-sql.md) | Parámetros, listas cerradas, mínimo privilegio | 45 min |
| 2 | [XSS](1-teoria/02-xss.md) | Tres tipos, codificación, CSP | 45 min |
| 3 | [CSRF y sesiones](1-teoria/03-csrf-y-sesiones.md) | SameSite, tokens, ciclo de la sesión | 45 min |
| 4 | [Encontrar fallas](1-teoria/04-encontrar-fallas.md) | Fuente y sumidero, herramientas, pruebas | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Inyección SQL](2-ejercicios/01-inyeccion-sql/README.md) | Atacar y corregir una tienda | 90 min |
| 2 | [XSS](2-ejercicios/02-xss/README.md) | Provocar los tres tipos y agregar CSP | 60 min |
| 3 | [CSRF](2-ejercicios/03-csrf/README.md) | Detener transferencias desde un sitio ajeno | 60 min |

### 3. Proyecto (3,5 horas)

[Cerrar las puertas](3-proyecto/README.md): encontrar y corregir las fallas de la aplicación heredada de tu dominio, con pruebas.

### 4. Recursos y glosario

- [Documentación oficial](4-recursos/webgrafia/README.md)
- [Libros y guías gratuitos](4-recursos/ebooks-free/README.md)
- [Glosario](5-glosario/README.md): de aquí salen las preguntas del quiz de la siguiente clase
- [Rúbrica de evaluación](rubrica-evaluacion.md)

## ⏱️ Distribución del tiempo

| Actividad | Tiempo |
| --- | --- |
| Teoría | 3 h |
| Ejercicios | 3,5 h |
| Proyecto | 3,5 h |
| **Total** | **10 h** |

## 📌 Entregables

1. Ejercicios resueltos, con las respuestas a las preguntas de cada paso.
2. Proyecto, con `USO-IA.md`.
3. Quiz y sustentación en la clase siguiente. Lo que no puedas explicar o modificar en vivo no suma.

## ⚠️ Nota ética

Practica solo en el laboratorio. Probar estas entradas en un sitio ajeno sin autorización es delito en Colombia (Ley 1273 de 2009), aunque no causes daño. Si encuentras una falla por accidente, no la explotes: avisa por el canal del sitio.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 08](../week-08/README.md) | [🏠 Bootcamp](../README.md) | [Semana 10](../week-10/README.md) |

<p align="center"><em>Semana 9 de 16 • Seguridad de software I</em></p>
