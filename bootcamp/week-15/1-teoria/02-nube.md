# ☁️ Nube

## 🎯 Objetivos

- Repartir responsabilidades entre el proveedor y tú.
- Leer una política de permisos.
- Reconocer las configuraciones que más datos exponen.

## 1. El computador de otro

Alquilas capacidad por minutos y la controlas con una **API**. Eso cambia el perímetro: ya no hay una puerta del edificio, hay **credenciales**. Quien tenga las tuyas puede crear, copiar y borrar desde cualquier parte.

![Quién protege qué](../0-assets/02-responsabilidad.svg)

| | Servidor virtual | Plataforma administrada | Software como servicio |
| --- | :---: | :---: | :---: |
| Datos y quién accede | Tú | Tú | Tú |
| Aplicación | Tú | Tú | Proveedor |
| Sistema operativo | Tú | Proveedor | Proveedor |
| Edificio y equipos | Proveedor | Proveedor | Proveedor |

La primera fila **nunca** cambia. La mayoría de las fugas en la nube son de configuración del cliente, no fallas del proveedor.

## 2. Permisos

Una política dice **quién** puede hacer **qué** sobre **cuál** recurso:

```json
{
  "Effect": "Allow",
  "Action": "almacen:Leer",
  "Resource": "facturas/2026/*"
}
```

Las reglas son casi iguales en todos los proveedores:

1. Lo que no se permite está **negado**.
2. Una **negación expresa gana** a cualquier permiso.
3. `*` significa todo, y crece: incluye lo que se cree mañana.

`"Action": "*", "Resource": "*"` resuelve el error de hoy y prepara el incidente de mañana. En el caso de Capital One (semana 10), el servidor podía leer cientos de almacenes que no necesitaba.

Además de los permisos obvios, algunos permiten **conseguir más**: crear usuarios, modificar políticas o asignar un rol a una máquina. Quien los tenga es administrador, aunque la política no lo diga.

## 3. Identidades

- La cuenta **raíz** solo se usa para lo que nada más puede hacer. Con llave física o passkey (semana 02), y sin claves de API.
- **Personas**: entran con el proveedor de identidad de la organización y MFA, no con usuarios sueltos.
- **Programas**: con **roles** y credenciales temporales que vencen en minutos u horas. Una clave de larga duración es la que aparece en un repositorio.

## 4. Lo que se queda abierto

- **Almacenes públicos**. Hoy se crean cerrados; alguien los abre «un momento».
- **Copias y discos** compartidos con cualquiera.
- **Bases de datos** con dirección pública.
- **Servicio de metadatos** accesible mediante SSRF (semana 10): exige la versión que pide un token.
- **Regiones** que nadie usa y nadie mira, ideales para minar criptomonedas.

## 5. Ver y repetir

- **Infraestructura como código**: la configuración está en Git, se revisa como cualquier cambio y se analiza antes de aplicar.
- **Registros de la API** de la nube activados en todas las regiones, enviados a **otra cuenta** (semana 14).
- **Alertas de gasto**: muchas veces la factura es el primer aviso de una intrusión.
- **Cuentas separadas** para producción y pruebas: un error en una no alcanza a la otra.

En cuanto a la Ley 1581 (semana 13), el proveedor es **encargado** y tú sigues siendo responsable. Además importa **en qué país** quedan los datos: transmitirlos o transferirlos al exterior tiene reglas.

## ✅ Comprueba que lo entendiste

1. ¿Qué parte es siempre tu responsabilidad?
2. Una política permite `almacen:*` y otra niega `almacen:Borrar`. ¿Se puede borrar?
3. ¿Por qué el permiso de crear usuarios es tan delicado?

[← Contenedores](01-contenedores.md) · [Siguiente: Secretos →](03-secretos.md)
