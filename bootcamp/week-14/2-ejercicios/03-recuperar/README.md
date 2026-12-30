# 🔁 Ejercicio 03: Recuperar

**Tiempo**: 65 minutos

Haces copias, sufres un daño silencioso y descubres que la última copia no sirve. Después conduces un ejercicio de mesa.

```bash
docker compose -f labs/compose.yaml run --rm lab
mkdir -p ~/rec/datos ~/rec/copias && cd ~/rec
```

## Paso 1: Tres días de trabajo

```bash
copiar() { tar -czf copias/$1.tar.gz datos && sha256sum copias/$1.tar.gz >> copias/SHA256SUMS; }
echo 'cliente,saldo' > datos/saldos.csv
echo 'ana,100' >> datos/saldos.csv; copiar lunes
echo 'luis,250' >> datos/saldos.csv; copiar martes
sed -i 's/ana,100/ana,999/' datos/saldos.csv
echo 'eva,80' >> datos/saldos.csv; copiar miercoles
rm -r datos
```

El martes por la noche alguien modificó un saldo. El miércoles se hizo la copia y luego se perdió todo.

## Paso 2: Restaurar

```bash
sha256sum -c copias/SHA256SUMS
tar -xzf copias/miercoles.tar.gz && cat datos/saldos.csv
```

**Responde**: las tres copias están íntegras según el hash. ¿Sirve la del miércoles? ¿Qué garantiza el hash y qué no?

## Paso 3: Comparar

```bash
for day in lunes martes miercoles; do echo "$day"; tar -xzOf copias/$day.tar.gz datos/saldos.csv; done
```

**Responde**: ¿a qué copia vuelves? ¿Qué trabajo legítimo se pierde y cómo lo recuperarías? ¿Qué habría pasado si solo guardaras la última?

## Paso 4: Una copia que miente

```bash
truncate -s 90 copias/martes.tar.gz
sha256sum -c copias/SHA256SUMS
tar -tzf copias/martes.tar.gz
```

**Responde**: ¿cuándo prefieres enterarte de esto? Escribe la prueba automática que harías cada semana, y a quién avisa.

## Paso 5: Tus números

**Responde**: en este caso, ¿cuál fue el RPO real? Propón RPO y RTO para tu dominio. ¿Cuántas copias, dónde, y cuál no se puede modificar?

## Paso 6: Ejercicio de mesa

En grupos de tres o cuatro: una persona coordina, otra lleva la bitácora y las demás son técnica y comunicaciones. Lean un hecho cada **cinco minutos** y decidan antes de pasar al siguiente. Si trabajas a solas, escribe tu decisión en cada punto.

1. **08:10** — Dos personas informan que sus archivos tienen otra extensión y no abren.
2. **08:20** — Aparece una nota que pide dinero. El servidor de copias está en la misma red.
3. **08:40** — Un equipo de contabilidad envió 40 GB a internet durante la madrugada.
4. **09:00** — Un periodista llama y pregunta si es cierto.
5. **09:30** — La gerencia quiere pagar para abrir a las 10. La copia desconectada es de hace cinco días.

**Responde**:

- ¿Qué decidieron primero: aislar, apagar o investigar? ¿Por qué?
- ¿Qué cambió con el tercer hecho?
- ¿Qué información les faltó? Conviértela en dos acciones de preparación.

## ✅ Al terminar

- [ ] Restauré la copia correcta y expliqué por qué no era la última
- [ ] Propuse RPO y RTO con quien los aprueba
- [ ] Hay una bitácora del ejercicio de mesa con horas

[← Detectar](../02-detectar/README.md) · [Proyecto →](../../3-proyecto/README.md)
