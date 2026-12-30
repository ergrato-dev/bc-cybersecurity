# 💾 Datos en reposo

## 🎯 Objetivos

- Elegir a qué nivel cifrar según la amenaza.
- Explicar qué protege el cifrado de disco y en qué momento deja de hacerlo.
- Diseñar copias de seguridad cifradas que se puedan recuperar.

## 1. Tres estados

| Estado | Ejemplo | Protección habitual |
| --- | --- | --- |
| En reposo | Disco, USB, copia de seguridad | Cifrado de disco, archivo o campo |
| En tránsito | Navegador a servidor | TLS (semana 08) |
| En uso | Memoria del programa | Aislamiento, mínimo privilegio |

## 2. Dónde cifrar

| Nivel | Protege de | No protege de |
| --- | --- | --- |
| Disco completo | Robo del equipo **apagado** | Malware o alguien con la sesión abierta |
| Archivo o carpeta | Copia del archivo, nube ajena | Quien lo vea abierto |
| Base de datos (transparente) | Robo del disco del servidor | Una consulta SQL autorizada o inyectada |
| Campo en la aplicación | Copia de la base completa | Aplicación comprometida |

Son capas, no alternativas. **Cifrar el disco del servidor no detiene una SQL injection**: la base entrega los datos ya descifrados a quien pregunta.

![Qué capa detiene cada ataque](../0-assets/04-capas.svg)

## 3. Cifrado de disco completo

| Sistema | Herramienta |
| --- | --- |
| Windows | BitLocker, Cifrado de dispositivo |
| macOS | FileVault |
| Linux | LUKS |
| Android, iPhone | Activo de fábrica en equipos actuales, ligado al bloqueo de pantalla |

Usan el modo **XTS**, pensado para sectores de tamaño fijo. No autentica: no hay espacio para etiquetas. Su objetivo es la confidencialidad ante un robo.

Puntos que importan en la práctica:

- **Apagado no es suspendido.** En suspensión, la clave sigue en memoria. Para viajar con un equipo sensible, apágalo.
- **El bloqueo de pantalla cuenta.** Un disco cifrado con PIN `1234` tiene la fuerza de ese PIN, salvo que el hardware limite los intentos.
- **Guarda la clave de recuperación** fuera del equipo. Sin ella, un cambio de hardware puede dejarte sin datos.

### Borrar de verdad

Eliminar un archivo solo quita su referencia. En memorias SSD, sobrescribir tampoco garantiza borrar, porque el dispositivo reparte las escrituras. Si el disco estuvo **cifrado desde el principio**, basta destruir la clave.

## 4. Copias de seguridad

El cifrado protege la confidencialidad. Las copias protegen la **disponibilidad**, el pilar que ataca el ransomware.

**Regla 3-2-1**: 3 copias, en 2 medios distintos, 1 fuera del lugar. Hoy se agrega: una **desconectada o inmutable**, porque el ransomware busca y cifra también las copias que alcanza.

Una copia sin cifrar es una filtración en espera. Una copia cifrada cuya clave solo estaba en el servidor quemado es basura. Por eso:

1. Cifra **antes** de enviarla al proveedor.
2. Guarda la clave en un lugar distinto a la copia **y** al original.
3. **Restaura de prueba** con regularidad. Una copia que nunca se probó es una esperanza.

### Caso: robo de equipos sin cifrar

En 2006, un portátil del Departamento de Asuntos de Veteranos de Estados Unidos fue robado de una casa. Contenía datos de unos 26,5 millones de personas, sin cifrar. Con cifrado de disco, habría sido la pérdida de un computador.

## 5. Datos personales en Colombia

La Ley 1581 de 2012 establece, entre otros, el **principio de seguridad**: quien trata datos personales debe aplicar medidas técnicas para evitar su pérdida o acceso no autorizado. No ordena un algoritmo. El cifrado es una de las formas razonables de cumplir, y se justifica según el dato y el riesgo. La semana 13 desarrolla el tema.

Antes de cifrar un dato, hazte una pregunta más barata: **¿de verdad necesito guardarlo?** Lo que no se guarda no se filtra.

## ✅ Comprueba que lo entendiste

1. Te roban el portátil suspendido, con disco cifrado. ¿Estás protegido?
2. ¿Qué capa detiene a un administrador de base de datos curioso?
3. Diseña un 3-2-1 para tus archivos de estudio, con lo que ya tienes.

[← Administrar claves](03-administrar-claves.md) · [Ejercicios →](../2-ejercicios/01-ecb-y-patrones/README.md)
