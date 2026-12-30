# 🕵️ Proyecto: Del registro al informe

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-14-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

Una clienta de la organización de tu dominio llama: recibió un correo con datos que solo estaban en el sistema. Tienes el registro de ese día. Programas las reglas que habrían avisado, reconstruyes lo ocurrido y escribes el informe.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `detector.py` | Reglas y análisis por completar |
| `eventos.jsonl` | Registro del 20 de noviembre, un evento por línea |
| `test_detector.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `informe.md` | Plantilla del informe |

Cada evento tiene `momento`, `ip`, `usuario`, `accion` (`login`, `ver`, `exportar`), `objeto`, `resultado` (`exito` o `fallo`) y `hash`, encadenado con el anterior.

Copia la carpeta a `bootcamp/week-14/3-proyecto/mi-entrega/`, que Git ignora:

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-14/3-proyecto/mi-entrega
python -m unittest -v
python detector.py eventos.jsonl
```

## Incremento 1: detectar

1. **`first_broken`**: comprueba la cadena de hashes. Si el registro fue alterado, el análisis no vale.
2. **`burst`**: decide si en alguna ventana de tiempo hubo demasiados valores **distintos**.
3. **Tres reglas** que usan `burst`: fuerza bruta, rociado y recorrido de registros.

**Se entrega cuando** pasan `TestCadena` y `TestReglas`.

## Incremento 2: responder

1. **`compromised`**: cuentas en las que se logró entrar desde un origen sospechoso.
2. **`affected`**: qué registros vio o exportó ese origen. Es la lista de a quién informar.
3. **`informe.md`**, para tu dominio y con lo que muestran **tus** resultados: línea de tiempo, impacto, contención, comunicación a las personas afectadas y acciones.
4. **Una prueba propia.**

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué la fuerza bruta y el rociado necesitan agrupar por campos distintos.
- Cuál es la falsa alarma del registro y cómo la distinguiste.
- Qué no puedes afirmar con este registro.

En la sustentación se te entregará otro registro. Ejecutas tu detector y cuentas qué pasó.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] La carpeta completa, con `informe.md`
- [ ] Todas las pruebas pasan
- [ ] El informe no culpa a personas
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-registrar/README.md) · [Semana](../README.md)
