# 🧅 Ejercicio 03: Cebolla

**Tiempo**: 65 minutos · **Archivo**: `cebolla.py`

Construyes un modelo de Tor y observas qué sabe cada nodo.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-13/2-ejercicios/03-cebolla
```

## Paso 1: Predecir

Sin mirar la teoría, escribe qué crees que ve cada nodo: ¿de quién recibe, a quién envía, qué lee?

## Paso 2: Envolver

Completa `wrap`. El orden importa: la capa de **afuera** es la que abre el nodo de **entrada**.

```bash
python cebolla.py
```

Si obtienes `InvalidToken`, estás cifrando en el orden equivocado.

**Responde**: completa esta tabla con lo que muestra la salida.

| Nodo | ¿Conoce tu equipo? | ¿Conoce el destino? | ¿Lee el mensaje? |
| --- | :---: | :---: | :---: |
| Entrada | | | |
| Intermedio | | | |
| Salida | | | |

## Paso 3: El nodo de salida

El nodo de salida lee «hola, soy una consulta». Cifra el mensaje **antes** de envolverlo, con una clave que solo conocen tú y el destino:

```python
site_key = Fernet.generate_key()
secret = Fernet(site_key).encrypt(b"hola, soy una consulta").decode()
travel(wrap(secret, "sitio.example"))
```

**Responde**: ¿qué protocolo de la semana 08 hace este papel?

## Paso 4: Un solo nodo

Cambia `RELAYS` a `["entrada"]` y ejecuta.

**Responde**: ¿a qué servicio de la semana 07 se parece? ¿Qué sabe ese único nodo?

## Paso 5: Nodos cómplices

Vuelve a tres nodos.

**Responde**:

1. Si una misma persona controla la entrada **y** la salida, ¿qué puede averiguar aunque no lea el intermedio?
2. Tor cambia de circuito cada cierto tiempo, pero conserva el mismo nodo de **entrada** durante semanas. ¿Por qué cambiarlo a menudo sería peor?

## Paso 6: Personas

Indica qué falló en cada caso, y qué debió hacer la persona:

1. Usa Tor para una denuncia anónima y adjunta un documento con su nombre en las propiedades.
2. Entra por Tor a su correo personal y desde ahí escribe la denuncia.
3. Usa Tor en la red de la empresa. Ese día es la única persona conectada a Tor en el edificio.

El tercer caso ocurrió: en 2013, un estudiante de Harvard envió por Tor una amenaza falsa de bomba. Lo identificaron porque era de los pocos conectados a Tor desde la red de la universidad en ese momento.

## ✅ Al terminar

- [ ] Los tres nodos muestran información distinta
- [ ] Ningún nodo conoce ambos extremos
- [ ] Explico por qué Tor no reemplaza a HTTPS

[← Reidentificar](../02-reidentificar/README.md) · [Proyecto →](../../3-proyecto/README.md)
