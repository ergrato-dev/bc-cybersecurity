# 📋 SBOM: saber qué tienes

## 🎯 Objetivos

- Explicar para qué sirve un inventario de software.
- Leer un documento CycloneDX.
- Diseñar un proceso de actualización que se mantenga.

## 1. La pregunta de diciembre

El 10 de diciembre de 2021 se conoció **Log4Shell**: bastaba que una aplicación Java registrara cierto texto para que un atacante ejecutara código en ella. La biblioteca estaba en todas partes, casi siempre como dependencia transitiva o dentro de productos comprados.

El arreglo era sencillo. Lo difícil fue responder: **¿dónde la tenemos?** Hubo organizaciones que tardaron semanas. Las que tenían un inventario tardaron minutos.

## 2. Qué es

Un **SBOM** (*Software Bill of Materials*) es la lista de componentes de un programa, en un formato que otra herramienta puede leer. Como la tabla de ingredientes de un alimento: no dice si es bueno, y sin ella no puedes saber si contiene algo que te hace daño.

Hay dos formatos comunes, **CycloneDX** (OWASP) y **SPDX** (norma ISO). Un fragmento del primero:

```json
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.6",
  "components": [
    {
      "type": "library",
      "name": "requests",
      "version": "2.31.0",
      "purl": "pkg:pypi/requests@2.31.0"
    }
  ]
}
```

El **purl** identifica el paquete sin ambigüedad: ecosistema, nombre y versión. Un `requests` de PyPI y uno de npm son cosas distintas.

![Del inventario a la decisión](../0-assets/04-sbom.svg)

## 3. Cuándo se genera

| Origen | Ventaja | Límite |
| --- | --- | --- |
| Archivo de bloqueo | Exacto y rápido | No ve lo que agrega la imagen |
| Imagen de contenedor | Incluye el sistema operativo | Puede no reconocer un binario copiado a mano |
| Programa ya compilado | Sirve para lo que compraste | Es una aproximación |

Genera uno **por cada versión publicada** y guárdalo. El valor aparece meses después, cuando se conoce una falla nueva: se vuelven a comparar los SBOM viejos sin tocar el código.

Un SBOM que nadie consulta es papeleo. Y contiene información útil para un atacante, así que decide a quién se entrega.

En la Unión Europea, la **Ley de Ciberresiliencia** exigirá a los fabricantes de productos digitales, desde diciembre de 2027, documentar sus componentes. Afecta también a quien exporta software allá.

## 4. Mantenerse al día

Actualizar poco y seguido cuesta menos que un salto grande con prisa:

1. Una herramienta como **Dependabot** o **Renovate** propone el cambio, con la espera configurada.
2. Las **pruebas** dicen si algo se rompió. Sin pruebas, nadie se atreve a actualizar.
3. Un análisis en CI **detiene** el cambio si supera el umbral acordado.
4. Una revisión periódica retira lo que ya no se usa y lo que no tiene mantenimiento.

Atento al **fin de vida** (EOL): un producto sin soporte no recibe arreglos ni, muchas veces, CVE. Que el analizador no muestre nada no significa que esté sano.

## ✅ Comprueba que lo entendiste

1. ¿Qué pregunta permite responder un SBOM en minutos?
2. ¿Por qué guardar el de versiones antiguas?
3. Tu imagen y tu `uv.lock` producen listas distintas. ¿Por qué?

[← Cadena de suministro](03-cadena-de-suministro.md) · [Ejercicios →](../2-ejercicios/01-puntuar/README.md)
