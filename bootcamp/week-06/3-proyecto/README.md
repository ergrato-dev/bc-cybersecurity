# 📝 Proyecto: Documentos firmados

**Tiempo**: 3,5 horas · **Entrega**: carpeta `week-06-apellido-nombre/` en tu repositorio

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## El encargo

En tu dominio se emiten documentos que otros deben poder comprobar: una fórmula, un acta, un certificado de estudio, una orden. Construyes un módulo que los firma y otro que comprueba quién firmó, si tenía autorización y si esta seguía vigente.

## Archivos iniciales

En [starter/](starter/):

| Archivo | Contenido |
| --- | --- |
| `signed_docs.py` | Módulo por completar |
| `test_signed_docs.py` | Pruebas. No las modifiques: agrega las tuyas al final |
| `decisiones.md` | Plantilla de tu justificación |

Copia los archivos a `bootcamp/week-06/3-proyecto/mi-entrega/`, que Git ignora, y trabaja en el [entorno de prácticas](../../../labs/README.md):

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-06/3-proyecto/mi-entrega
python -m unittest -v
```

## Incremento 1: firmar y verificar

Un **paquete** contiene el documento, sus datos (nombre y tipo) y la firma Ed25519.

1. **`sign`**: firma los bytes que devuelve `signing_input`, ya hecha: incluye el nombre, el tipo y el hash del documento.
2. **`verify`**: comprueba la firma con la clave pública **recibida como argumento** y devuelve el documento. Si falla, lanza `DocumentError`.

**Se entrega cuando** pasa la clase `TestFirma`.

## Incremento 2: la autoridad

Quien recibe el documento no conoce la clave de cada firmante, pero sí el certificado de la institución.

1. **`issue`**: la institución emite un certificado para un firmante. No puede emitir otros.
2. **`check_certificate`**: rechaza si no lo firmó la institución, si está fuera de fechas o si su número está en la lista de revocados.
3. **`verify_with_ca`**: comprueba primero el certificado y después el documento. Devuelve firmante y contenido.
4. **`decisiones.md`** y **una prueba propia**, con un documento de tu dominio.

**Se entrega cuando** pasan todas las pruebas, incluida la tuya.

## Qué debes poder explicar

- Por qué `verify` no toma la clave pública del paquete.
- Por qué se firma también el nombre y el tipo.
- Qué ocurre con los documentos ya firmados si se revoca un certificado.

En la sustentación se te pedirá alterar un campo y predecir qué función lo detecta.

## Alcance

Es una firma técnica de práctica. No tiene los efectos legales de una firma emitida por una entidad de certificación autorizada.

## Evaluación

[Rúbrica de la semana](../rubrica-evaluacion.md): incremento 1, 18 puntos; incremento 2, 12 puntos.

## Lista de entrega

- [ ] `signed_docs.py`, `test_signed_docs.py` y `decisiones.md`
- [ ] Todas las pruebas pasan
- [ ] No hay claves privadas ni datos de personas reales
- [ ] `USO-IA.md` completo

[← Ejercicios](../2-ejercicios/01-rsa-y-diffie-hellman/README.md) · [Semana](../README.md)
