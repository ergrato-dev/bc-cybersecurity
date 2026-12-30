# 🫆 Huella y reidentificación

## 🎯 Objetivos

- Explicar por qué muchos datos comunes juntos son únicos.
- Medir unicidad con bits y con k-anonimato.
- Distinguir seudonimizar de anonimizar.

## 1. La huella del navegador

Cada navegador informa cosas para mostrar bien una página: idioma, zona horaria, tamaño de pantalla, tipografías, tarjeta gráfica. Ninguna te identifica. La **combinación**, con frecuencia, sí.

Se diferencia de una cookie en tres aspectos: no se guarda en tu equipo, no la puedes borrar y no se nota.

![Cada dato reduce el grupo](../0-assets/02-embudo.svg)

Se mide en **bits**, como la entropía de la semana 02. Un dato que comparte la mitad de la gente aporta 1 bit; uno que comparte 1 de cada 1000, casi 10. Para distinguir a una persona entre 8.000 millones bastan **33 bits**.

La defensa resulta poco intuitiva: no es bloquear más, es **parecerse a los demás**. Una configuración muy personalizada te hace único. Tor Browser intenta que todos sus usuarios se vean iguales; Brave y Firefox alteran o limitan lo que entregan.

## 2. Quitar el nombre no basta

En los años noventa, Massachusetts publicó datos médicos de empleados públicos sin nombres. La investigadora Latanya Sweeney los cruzó con el censo electoral, que costaba 20 dólares, usando fecha de nacimiento, sexo y código postal. Encontró el historial del gobernador. Estimó que esos tres datos identificaban a cerca del **87 %** de la población de Estados Unidos.

Esos campos se llaman **cuasi-identificadores**: inofensivos por separado.

### Caso: AOL, 2006

La empresa publicó 20 millones de búsquedas para investigación y reemplazó cada usuario por un número. Periodistas identificaron en días a la usuaria 4417749, una mujer de 62 años, por lo que buscaba: jardineros de su pueblo y personas con su apellido.

## 3. Cuatro cosas distintas

| Técnica | Qué hace | ¿Sigue siendo dato personal? |
| --- | --- | :---: |
| **Cifrar** | Oculta con una clave | Sí |
| **Seudonimizar** | Reemplaza el identificador; existe una forma de volver | Sí |
| **Agregar** | Publica totales | Depende del tamaño del grupo |
| **Anonimizar** | Nadie puede volver a la persona, ni cruzando | No |

Para seudonimizar un documento o un correo, un hash simple no sirve: hay pocos números de cédula y se prueban todos en segundos. Se usa **HMAC** con una clave guardada aparte (semana 04).

## 4. k-anonimato

Un conjunto es **k-anónimo** si cada combinación de cuasi-identificadores aparece en al menos **k** personas. Con k = 5, cruzar los datos te deja ante un grupo de cinco, no ante una persona.

Se logra **generalizando** (la década en lugar de la fecha, el departamento en lugar del municipio) o **suprimiendo** los grupos pequeños.

Tiene un límite: si las cinco personas del grupo tienen el **mismo** diagnóstico, ya sabes cuál es. Y no resiste cruces repetidos con datos nuevos. Por eso se prefiere publicar totales, y existe la **privacidad diferencial**, que agrega ruido calculado a los resultados. La usó el censo de Estados Unidos en 2020.

Cada paso hacia la privacidad quita utilidad. Un mapa de contagios por país es muy privado y poco útil. No hay un valor correcto: hay una decisión que se justifica.

## ✅ Comprueba que lo entendiste

1. ¿Por qué instalar diez extensiones de privacidad puede hacerte **más** reconocible?
2. ¿Seudonimizar saca los datos del alcance de la ley?
3. Tres campos de tu dominio que juntos identifiquen a alguien.

[← Rastreo](01-rastreo.md) · [Siguiente: Tor y herramientas →](03-tor-y-herramientas.md)
