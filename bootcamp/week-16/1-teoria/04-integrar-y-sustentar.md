# 🎓 Integrar y sustentar

## 🎯 Objetivos

- Revisar un sistema completo sin perderte en los detalles.
- Preparar una sustentación con evidencia.
- Decidir tu siguiente paso.

## 1. Las piezas juntas

Cada semana trataste una capa. En un sistema real fallan las **uniones**: las claves están bien guardadas, pero el registro las escribe; la ruta comprueba el dueño, pero la exportación no.

![Un sistema, muchas capas](../0-assets/04-capas.svg)

Para revisar un sistema, sigue **un dato** de principio a fin:

1. ¿Quién lo entrega y cómo sé que es esa persona? (02)
2. ¿Por dónde viaja? (07, 08)
3. ¿Qué hace el programa con él? (09)
4. ¿Quién más puede verlo o cambiarlo? (10)
5. ¿Cómo se guarda? (04, 05)
6. ¿Con qué componentes y dónde corre? (12, 15)
7. ¿Para qué se pidió y cuándo se borra? (13)
8. Si algo sale mal, ¿cómo me entero? (14)

Si una pregunta no tiene respuesta, ahí está tu primer hallazgo.

## 2. Priorizar con poco tiempo

Tienes 3,5 horas y más de diez fallas. Ordena por riesgo, corrige una, ejecuta las pruebas, guarda en Git y sigue con la otra. Cambiar todo a la vez deja un sistema roto y sin saber por qué.

«No alcancé a corregir esto, y el riesgo es este» es una respuesta profesional. Esconderlo no.

## 3. La sustentación

Diez minutos por persona:

| Minutos | Qué |
| ---: | --- |
| 2 | El sistema y su principal amenaza |
| 3 | Demostración: una falla **antes** y **después** |
| 2 | Una decisión que tomaste y su alternativa |
| 1 | El riesgo que queda |
| 2 | Un cambio en vivo |

- **Ensaya** con el reloj y con el laboratorio encendido.
- Muestra **evidencia**: una prueba en rojo que pasa a verde vale más que una diapositiva.
- Si no sabes algo, dilo y explica cómo lo averiguarías.
- Ten un plan si falla la demostración: capturas o la salida guardada.

## 4. Lo que este bootcamp no cubre

Conviene saberlo para no prometer de más. Aquí viste fundamentos. Quedaron por fuera, entre otros, sistemas industriales, seguridad móvil, análisis forense de equipos y Active Directory.

## 5. Qué sigue

| Si te gustó… | Busca |
| --- | --- |
| Corregir código | Seguridad de aplicaciones, DevSecOps |
| Registros e incidentes | Analista de un centro de operaciones (SOC) |
| Encontrar fallas | [Hacking Ético](https://github.com/ergrato-dev/bc-hacking-etico) |
| La ley y los procesos | Gobierno, riesgo y cumplimiento; protección de datos |
| Infraestructura | Seguridad en la nube |

En cualquiera ayudan tres hábitos: practicar en entornos autorizados, escribir lo que aprendes y leer informes de incidentes reales. Una certificación ordena el estudio y puede abrir puertas; no reemplaza poder explicar lo que hiciste.

Y un principio para siempre: el acceso que te den es **confianza**. Se pierde una sola vez.

## ✅ Comprueba que lo entendiste

1. Sigue un dato de tu dominio por las ocho preguntas. ¿Dónde te detuviste?
2. ¿Qué falla mostrarás antes y después?
3. ¿Qué harías distinto si repitieras el bootcamp?

[← Capture The Flag](03-ctf.md) · [Ejercicios →](../2-ejercicios/01-alcance/README.md)
