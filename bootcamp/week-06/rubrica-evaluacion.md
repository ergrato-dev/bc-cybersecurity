# 📋 Rúbrica de evaluación - Semana 06

**Cifrado asimétrico y PKI** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 📊 Distribución

| Evidencia | Peso | Cómo se obtiene |
| --- | ---: | --- |
| 🧠 Conocimiento | 30 | Quiz (15) y sustentación (15) en la clase siguiente |
| 💪 Desempeño | 40 | Ejercicios guiados y sus preguntas |
| 📦 Producto | 30 | Proyecto: incremento 1 (18) e incremento 2 (12) |

## 🧠 Conocimiento (30)

| Criterio | Logrado (100 %) | En proceso (60 %) | No logrado (0 %) |
| --- | --- | --- | --- |
| Uso de las claves | Elige bien la clave en los cuatro casos y explica por qué | Acierta en cifrado o en firma | Cifra con la privada propia para que otro lea |
| Acuerdo de claves | Explica Diffie-Hellman, el intermediario y el secreto hacia adelante | Explica el acuerdo sin sus límites | Cree que el secreto viaja por el canal |
| Confianza | Recorre una cadena y dice qué se comprueba en cada paso | Nombra la CA sin explicar su función | Cree que el candado garantiza honestidad |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 RSA y Diffie-Hellman | 14 | Clave robada y resultado del intermediario; cálculo en papel |
| 02 Firmas | 12 | Los cuatro casos correctos, con cada falla explicada |
| 03 Una CA propia | 14 | Certificado verificado; tabla de errores completa |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: firmar | 8 | El paquete sobrevive a JSON y firma nombre y tipo |
| Incremento 1: verificar | 10 | Pasa `TestFirma`; no usa claves del paquete |
| Incremento 2: autoridad | 8 | Pasa `TestAutoridad` |
| Incremento 2: decisiones y prueba propia | 4 | Revocación razonada para su dominio |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
