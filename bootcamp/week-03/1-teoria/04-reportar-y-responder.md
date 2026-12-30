# 🚨 Reportar y responder

## 🎯 Objetivos

- Ordenar las primeras acciones según lo que se entregó.
- Conservar evidencia útil.
- Redactar un reporte que permita actuar.

## 1. Los primeros minutos

La rapidez del reporte importa más que la perfección. Un atacante con una clave puede tardar minutos en usarla. Quien reporta en cinco minutos protege a todos; quien calla por vergüenza le regala horas.

De ahí una decisión de diseño: **reportar debe ser fácil y no tener castigo**.

| Qué ocurrió | Primera acción | Después |
| --- | --- | --- |
| Solo recibí el mensaje | Reportar, no reenviar a compañeros | Borrar cuando lo indiquen |
| Abrí el enlace y no escribí nada | Cerrar y reportar | Actualizar el navegador y vigilar |
| Escribí mi contraseña | Cambiarla **desde otro equipo o sitio legítimo** y cerrar todas las sesiones | Revisar reglas de reenvío y métodos de MFA; cambiarla donde se repita |
| Entregué un código de MFA | Lo anterior y retirar dispositivos desconocidos | Avisar a soporte: la sesión puede seguir abierta |
| Ejecuté un archivo | Desconectar de la red, **sin apagar** | Esperar al equipo técnico |
| Hice un pago | Llamar al banco ya, por el número oficial | Denunciar con los comprobantes |

¿Por qué no apagar? La memoria del equipo contiene evidencia que se pierde al apagarlo. Desconectar de la red detiene la comunicación y conserva ese contenido.

**Las reglas de reenvío** se olvidan a menudo. Tras entrar a un correo, es común que el atacante cree una regla que le copia todo. Cambiar la clave no la elimina.

## 2. Conservar evidencia

- **El mensaje original** en formato `.eml`, con encabezados. Una captura de pantalla no los tiene.
- **Direcciones neutralizadas** al escribirlas en un reporte: `hxxps://banc0[.]example`. Así nadie hace clic por accidente.
- **Hora exacta** y zona horaria.
- **Qué hiciste**, sin adornos. «Escribí mi clave a las 10:42» sirve más que «creo que algo raro pasó».

## 3. A quién reportar en Colombia

| Situación | Canal |
| --- | --- |
| Cuenta o equipo institucional | Primero el área de TI o seguridad de la organización |
| Orientación y reporte ciudadano | CAI Virtual de la Policía Nacional: [caivirtual.policia.gov.co](https://caivirtual.policia.gov.co/) |
| Incidente en una entidad u organización | ColCERT: [colcert.gov.co](https://www.colcert.gov.co/) |
| Pago o dato bancario | Tu banco, por el número de su sitio oficial o del reverso de la tarjeta |
| Dominio o sitio falso | El registrador del dominio, el proveedor de alojamiento y la entidad suplantada |

Los canales cambian. Comprueba la dirección en el sitio oficial antes de incluirla en un procedimiento.

## 4. Un reporte que sirve

```text
Asunto: Posible phishing recibido - 2026-03-12

1. Qué pasó:   correo que suplanta al Banco Andino y pide «validar» la cuenta.
2. Cuándo:     recibido 10:31, abierto 10:40 (hora de Colombia).
3. Qué hice:   abrí el enlace y escribí usuario y contraseña. No di código.
4. Ya hice:    cambié la clave desde el teléfono a las 10:47 y cerré sesiones.
5. Alcance:    la misma clave estaba en el correo personal; también la cambié.
6. Evidencia:  adjunto el .eml. Enlace: hxxps://banc0-andino[.]example/validar
7. Necesito:   revisar si hubo ingresos entre 10:40 y 10:47.
```

Responde qué, cuándo, qué se hizo y **qué se necesita**. No busca culpables.

## 5. Medir lo que importa

Muchos programas miden cuántas personas hacen clic en un simulacro. Esa cifra nunca llega a cero, y perseguirla genera desconfianza. Son mejores indicadores:

- **tiempo hasta el primer reporte**: desde ahí se puede proteger a los demás;
- **porcentaje de personas que reportan**;
- **daño posible de un clic**: con passkeys y doble aprobación, tiende a cero.

En la semana 14 se estudia la respuesta a incidentes completa.

## ✅ Comprueba que lo entendiste

1. Escribiste tu clave en un sitio falso. Ordena: reportar, cerrar sesiones, cambiar la clave, revisar reglas de reenvío.
2. ¿Por qué `hxxps` y `[.]`?
3. ¿Qué indicador usarías para saber si tu organización mejora?

[← Fraude con IA](03-fraude-con-ia.md) · [Ejercicios →](../2-ejercicios/01-analizar-correos/README.md)
