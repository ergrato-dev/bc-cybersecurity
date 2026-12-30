# 🔁 Recuperar y aprender

## 🎯 Objetivos

- Diseñar copias que sirvan ante un ataque.
- Fijar RPO y RTO con quien usa el sistema.
- Conducir una revisión sin culpables.

## 1. Copias que sobreviven

Un programa de **ransomware** cifra los datos y pide un rescate. Los grupos actuales entran días antes, buscan las copias y las destruyen primero. Además **roban** la información y amenazan con publicarla: la copia te devuelve la operación, no la confidencialidad.

La regla **3-2-1**: tres copias, en dos medios distintos, una fuera del sitio. Hoy se agrega: **una que no se pueda modificar** o esté desconectada, y **cero errores** al probarla.

![Copias 3-2-1-1-0](../0-assets/04-copias.svg)

Una carpeta sincronizada **no** es una copia: sincroniza también el borrado y el cifrado.

## 2. Dos números

- **RPO**: cuánta información se puede perder. Copia diaria, hasta 24 horas de trabajo.
- **RTO**: cuánto se puede estar sin servicio.

```text
última copia ········ incidente ················ servicio restaurado
     └──── RPO ────┘└─────────── RTO ───────────┘
```

Los define **quien usa el sistema**, no quien lo administra. Un RPO de cinco minutos cuesta mucho más que uno de un día. Una panadería y una sala de urgencias no necesitan lo mismo.

## 3. Restaurar es la prueba

Una copia que nunca se restauró es una **esperanza**.

### Caso: GitLab, 2017

Durante una falla, una persona del equipo borró por error la base de datos principal. Había cinco mecanismos de copia y **ninguno** funcionó como se esperaba: uno llevaba tiempo fallando y los avisos no llegaban a nadie. Recuperaron una copia de seis horas antes, hecha a mano por casualidad. Publicaron todo el proceso, en vivo.

Al restaurar tras un ataque:

1. Elige una copia **anterior a la intrusión**, no la última. Hay que saber cuándo entraron.
2. Restaura en un entorno **limpio** y con la entrada ya corregida.
3. Cambia todos los secretos que estuvieron al alcance.
4. Vigila de cerca durante semanas.

### ¿Pagar?

Las autoridades lo desaconsejan: financia el delito, no garantiza la recuperación ni que borren lo robado, y puede violar sanciones. Quien tiene copias probadas no necesita responder esa pregunta con prisa.

## 4. Revisión sin culpables

A los pocos días se reúne el equipo y escribe qué ocurrió. La regla: se analiza el **sistema**, no a la persona. «Juan hizo clic» no lleva a ninguna mejora. «Un solo clic dio acceso a todo, y tardamos 9 días en notarlo» señala dos.

Si se castiga a quien informa, la próxima vez nadie avisa. Lo viste en la semana 03.

Un informe útil contiene:

1. **Resumen** para alguien no técnico.
2. **Línea de tiempo**, con la hora de entrada, la de detección y la de contención.
3. **Impacto**: a quién y qué.
4. **Causas**, en plural.
5. **Qué funcionó.**
6. **Acciones**, con responsable y fecha.

Mide dos tiempos: **de la entrada a la detección** y **de la detección a la contención**. Mejorar significa acortarlos.

## ✅ Comprueba que lo entendiste

1. ¿Por qué la última copia puede ser mala idea?
2. Propón RPO y RTO para tu dominio y di quién debería aprobarlos.
3. Reescribe sin culpar: «la practicante subió la clave a GitHub».

[← Respuesta](03-respuesta.md) · [Ejercicios →](../2-ejercicios/01-registrar/README.md)
