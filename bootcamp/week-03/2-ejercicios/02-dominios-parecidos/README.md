# 🔎 Ejercicio 02: Dominios parecidos

**Tiempo**: 75 minutos · **Archivo**: `lookalike.py`

Programas tres formas de detectar imitaciones y descubres los errores que comete cada una.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-03/2-ejercicios/02-dominios-parecidos
```

## Paso 1: Encuentra al dueño

Predice antes de ejecutar:

```bash
python -c "
from lookalike import owner
for h in ('www.banco-andino.example', 'banco-andino.example.portal-pagos.example', 'pagos.tienda.com.co'):
    print(owner(h))"
```

**Responde**: ¿qué devolvería el tercero si `com.co` no estuviera en la lista? ¿Por qué sería grave?

## Paso 2: Dos «a» distintas

```bash
python -c "
for letra in ('a', 'а'):
    print(letra, hex(ord(letra)))
print('bаnco.example'.encode('idna'))"
```

Se ven iguales y son caracteres diferentes. La forma `xn--` es la que viaja por la red y la que un navegador puede mostrar para advertirte.

## Paso 3: Completa el esqueleto

```bash
python lookalike.py
```

Fíjate en `rnercadito.example`: se detecta por distancia, no por apariencia. En `skeleton`, reemplaza `rn` por `m` y ejecuta de nuevo. El motivo debe cambiar a «caracteres que se confunden».

## Paso 4: Provoca errores

Agrega a `hosts`:

- un dominio **legítimo e inventado** que el programa marque como imitación (falso positivo);
- una imitación que el programa **no** detecte (falso negativo).

**Responde**: ¿qué error es peor para un banco? ¿Y para el filtro de correo de un colegio? No hay una sola respuesta: justifica la tuya.

## Paso 5: Ajusta el umbral

Cambia `<= 2` por `<= 5` en `assess`. Predice qué pasa con tu dominio legítimo y ejecuta. Restaura el 2.

**Responde**: ¿qué se gana y qué se pierde al subir el umbral?

## ✅ Al terminar

- [ ] `rnercadito.example` se detecta por apariencia
- [ ] Tengo un falso positivo y un falso negativo propios
- [ ] Explico qué cambia al mover el umbral

[← Analizar correos](../01-analizar-correos/README.md) · [Siguiente: Simulacro de respuesta →](../03-simulacro-de-respuesta/README.md)
