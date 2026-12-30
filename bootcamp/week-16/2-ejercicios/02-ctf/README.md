# 🏴 Ejercicio 02: CTF

**Tiempo**: 105 minutos · **Archivos**: `retos/`, `verificar.py`

Siete retos, uno por cada error que ya estudiaste. En equipos de dos o tres, o a solas.

```bash
docker compose -f labs/compose.yaml run --rm lab
cp -r week-16/2-ejercicios/02-ctf ~/ctf && cd ~/ctf
ls retos
python verificar.py 1 'FLAG{prueba}'
```

Todas las banderas tienen la forma `FLAG{…}`. Resuelve en el orden que quieras. No hay que resolver los siete: con **cinco** y sus explicaciones completas el ejercicio.

| # | Reto | Puntos | Semana |
| ---: | --- | ---: | --- |
| 1 | Codificar no es cifrar | 50 | 04 |
| 2 | Animal favorito | 100 | 02, 04 |
| 3 | La misma clave dos veces | 150 | 05 |
| 4 | Tres contratos | 100 | 06 |
| 5 | El autor invisible | 50 | 13 |
| 6 | ¿Cuánto se llevó? | 150 | 14 |
| 7 | Lo borré en la siguiente línea | 100 | 15 |

## 1. Codificar no es cifrar

`retos/1/mensaje.txt` «está cifrado», según quien lo envió. No usó ninguna clave.

## 2. Animal favorito

`retos/2/usuario.txt` contiene una sal y el resultado de `sha256(sal + clave)`. Su dueña siempre usa un animal de `animales.txt` en minúscula, seguido de un año entre 1990 y 2026. La bandera es `FLAG{clave}`.

## 3. La misma clave dos veces

Dos mensajes se cifraron con XOR y **la misma** secuencia. Del primero se conoce el contenido. Están en `retos/3/`, en hexadecimal.

## 4. Tres contratos

En `retos/4/` hay tres versiones de un contrato, cada una con una bandera distinta y su firma Ed25519 en Base64. Solo una es auténtica.

## 5. El autor invisible

`retos/5/acta.docx` parece un acta cualquiera. Alguien olvidó limpiar sus propiedades.

## 6. ¿Cuánto se llevó?

`retos/6/eventos.jsonl` es el registro de un día. Una dirección falló al entrar en muchas cuentas, logró entrar en una y vio registros. La bandera es `FLAG{ip_cantidad}`, donde cantidad son los objetos **distintos** que vio con éxito. Ejemplo: `FLAG{192.0.2.1_12}`.

## 7. Lo borré en la siguiente línea

`retos/7/imagen.tar` es una imagen de contenedor simplificada. El archivo `manifiesto.json` indica el orden de las capas. La clave ya no está… en el resultado final.

## Pistas

Úsalas después de 15 minutos sin avanzar. Anota cuáles abriste: no quitan puntos.

<details><summary>Pista 1</summary>¿Qué alfabeto usa el texto? Después de la primera conversión, mira qué caracteres quedan. Son dos capas y un espejo.</details>
<details><summary>Pista 2</summary>¿Cuántas combinaciones hay? Un ciclo dentro de otro las recorre en menos de un segundo.</details>
<details><summary>Pista 3</summary>Si C1 = M1 ⊕ K y C2 = M2 ⊕ K, ¿qué obtienes con C1 ⊕ C2 ⊕ M1?</details>
<details><summary>Pista 4</summary>`openssl pkeyutl -verify -pubin -inkey … -rawin -in … -sigfile …`. La firma va en binario: usa `base64 -d`.</details>
<details><summary>Pista 5</summary>Un `.docx` es un ZIP. Python lo abre con `python -m zipfile -e`.</details>
<details><summary>Pista 6</summary>Primero agrupa los fallos por IP y cuenta usuarios distintos. No te confundas con quien olvidó su clave.</details>
<details><summary>Pista 7</summary>Hazlo como en el ejercicio 01 de la semana 15. Cada capa es otro `tar`.</details>

## Write-up

Elige **dos** retos y escribe para cada uno:

1. Qué viste y qué hipótesis tuviste primero.
2. Los pasos, con los comandos.
3. **Qué error real representa** y cómo se evita.

## ✅ Al terminar

- [ ] Al menos cinco banderas verificadas
- [ ] Dos *write-ups* que otra persona pudo repetir
- [ ] Puedo resolver uno en vivo, desde cero

[← Alcance](../01-alcance/README.md) · [Siguiente: Prueba guiada →](../03-prueba-guiada/README.md)
