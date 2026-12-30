# 🔎 Encontrar fallas

## 🎯 Objetivos

- Revisar código siguiendo un dato desde que entra hasta que se usa.
- Combinar revisión, análisis automático y pruebas.
- Escribir pruebas de seguridad que eviten que una falla regrese.

## 1. Seguir el dato

Casi todas las fallas de esta semana tienen la misma forma:

```text
fuente (dato no confiable)  →  camino  →  sumidero (lugar peligroso)
```

| Fuentes | Sumideros |
| --- | --- |
| `request.args`, `form`, `json`, `headers`, `cookies` | `execute(f"…")` |
| Archivos subidos y sus nombres | HTML sin codificar |
| Datos de la **propia base**, si los escribió un usuario | `os.system`, `subprocess(shell=True)` |
| Respuestas de otros servicios | `open(ruta)`, `redirect(url)`, `eval` |

![Seguir el dato de la fuente al sumidero](../0-assets/04-fuente-sumidero.svg)

Para revisar un archivo: busca los **sumideros**, que son pocos, y retrocede hasta ver de dónde viene cada valor. Es más rápido que leer de arriba hacia abajo.

La tercera fila sorprende: un dato guardado de forma segura se vuelve peligroso cuando otra consulta lo **pega** como texto. Es la inyección de **segundo orden**. «Viene de nuestra base» no significa «es confiable».

## 2. Herramientas

| Tipo | Qué hace | Límite |
| --- | --- | --- |
| **SAST** (Semgrep, CodeQL, Bandit) | Lee el código y busca patrones | Falsas alarmas; no entiende la lógica del negocio |
| **DAST** (ZAP) | Prueba la aplicación en marcha | Solo ve lo que alcanza a visitar |
| **SCA** | Revisa las dependencias (semana 12) | No ve tu código |
| Revisión humana | Entiende la intención | Lenta |

Funcionan mejor en **cada cambio**, dentro de la integración continua, que una vez al año. Un hallazgo el día en que se escribe se corrige en minutos.

Ninguna detecta bien que «una persona puede ver la factura de otra». El control de acceso, tema de la semana 10, exige pruebas escritas por quien conoce las reglas.

## 3. Pruebas de seguridad

Una falla corregida sin prueba **vuelve**. Se escriben como cualquier otra, desde el lado del abuso:

```python
def test_busqueda_no_interpreta_sql(self):
    response = self.client.get("/buscar", query_string={"q": "' OR '1'='1"})
    self.assertNotIn("Producto oculto", response.text)

def test_comentario_no_ejecuta_codigo(self):
    self.client.post("/comentar", data={"texto": "<script>x</script>"})
    self.assertNotIn("<script>x", self.client.get("/").text)
```

Comprueba primero que la prueba **falla** en el código vulnerable. Una que nunca ha fallado no demuestra nada.

Prueba también que lo legítimo funciona: «D'Angelo» debe poder registrarse.

## 4. Al corregir

1. Reproduce la falla y escribe la prueba.
2. Corrige la **causa**: parámetros o codificación, no un filtro para ese texto.
3. Busca el mismo patrón en **todo** el proyecto. Quien lo escribió una vez lo escribió varias.
4. Pregunta si alguien lo usó: revisa registros. Si hubo datos expuestos, es un incidente (semana 14).

### Caso: Equifax, 2017

La empresa perdió los datos de unos 147 millones de personas. La entrada fue una falla conocida en Apache Struts, con parche disponible **dos meses antes**. El aviso circuló y el análisis automático no encontró el sistema afectado, porque no estaba en el inventario. La herramienta solo revisó lo que le dijeron que existía.

## ✅ Comprueba que lo entendiste

1. ¿Por qué conviene empezar por los sumideros?
2. Tu herramienta no reporta nada. ¿Qué puedes concluir?
3. Explica una inyección de segundo orden con un campo de tu dominio.

[← CSRF y sesiones](03-csrf-y-sesiones.md) · [Ejercicios →](../2-ejercicios/01-inyeccion-sql/README.md)
