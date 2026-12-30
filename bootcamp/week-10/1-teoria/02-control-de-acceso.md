# 🚦 Control de acceso

## 🎯 Objetivos

- Distinguir autenticación de autorización.
- Reconocer escalada horizontal y vertical.
- Diseñar reglas centralizadas que nieguen por defecto.

## 1. Dos preguntas

- **Autenticación**: ¿quién eres? (semana 02)
- **Autorización**: ¿puedes hacer **esto**, sobre **este** dato, **ahora**?

La segunda se responde en **cada** petición. Es la categoría A01, la primera de la lista, porque ninguna herramienta la resuelve: depende de las reglas de tu negocio.

## 2. Cómo se rompe

![Escalada horizontal y vertical](../0-assets/02-escalada.svg)

**Horizontal**: acceder a lo de otro usuario del mismo nivel. Ana ve `/facturas/81`, cambia el número a 82 y aparece la de Luis. Se llama **IDOR** (referencia directa insegura) o, en APIs, **BOLA**. El servidor comprobó que hubiera sesión y no de quién era la factura.

**Vertical**: hacer algo de un rol superior. El botón «Eliminar usuario» no aparece para Ana, pero la ruta `/admin/usuarios/5/eliminar` le funciona si la escribe.

Otras formas:

- El navegador envía `"rol": "cliente"` y el servidor le cree.
- La página comprueba permisos y la **exportación a PDF** de los mismos datos no.
- Se revisa al leer y se olvida al modificar.
- A un empleado retirado le queda una sesión abierta.

### Caso: First American, 2019

Esta empresa de títulos de propiedad publicaba documentos en direcciones con un número. Al cambiarlo aparecían los de otra persona: extractos, números de identificación, transferencias. Quedaron expuestos unos **885 millones** de documentos, sin contraseña. No hizo falta ninguna herramienta.

## 3. Lo que parece protección

| Idea | Por qué no basta |
| --- | --- |
| Ocultar el botón | La petición se escribe a mano |
| Usar UUID en lugar de números | Dificulta adivinar, pero los identificadores aparecen en enlaces, registros y correos |
| Comprobar en JavaScript | Corre en el equipo del atacante |
| «Nadie conoce esa ruta» | Está en el código de la página y en el historial |

Los UUID son una buena capa **adicional**. La comprobación es obligatoria igual.

## 4. Hacerlo bien

**Negar por defecto.** Lo que no esté permitido de forma expresa se rechaza, incluidos roles y acciones desconocidos.

**Un solo lugar.** Una función decide, y todas las rutas la usan:

```python
def can(user, action, record) -> bool:
    if user["rol"] == "admin":
        return True
    if user["rol"] == "cliente":
        return action in ("ver", "editar") and record["dueno"] == user["nombre"]
    return False
```

Si la regla está repetida en veinte rutas, en una faltará.

**Que la consulta ya venga filtrada.** Es más difícil olvidarse:

```sql
SELECT … FROM facturas WHERE id = %s AND dueno = %s
```

PostgreSQL puede imponerlo él mismo con **seguridad por filas** (*row-level security*): aunque la aplicación olvide el filtro, la base no entrega filas ajenas.

**404 o 403.** Si la persona no debe saber que el registro existe, responde 404, igual que con uno inexistente. Si lo puede ver y no modificar, 403.

### Modelos

| Modelo | Decide según | Ejemplo |
| --- | --- | --- |
| RBAC | Rol | Los empleados editan |
| ABAC | Atributos | Solo si está abierto y es de su sede |
| ReBAC | Relaciones | Quien tenga compartida la carpeta |

Casi siempre se combinan: el rol abre la puerta y el atributo dice cuál dato.

## 5. Probarlo

Escribe la **matriz** antes que el código:

| | Ver propio | Ver ajeno | Editar propio | Eliminar |
| --- | :---: | :---: | :---: | :---: |
| Visitante | ❌ | ❌ | ❌ | ❌ |
| Cliente | ✅ | ❌ | ✅ | ❌ |
| Empleado | ✅ | ✅ | ✅ | ❌ |
| Admin | ✅ | ✅ | ✅ | ✅ |

Cada celda es una prueba. Las ❌ importan más: las ✅ las nota un usuario; las ❌, un atacante.

## ✅ Comprueba que lo entendiste

1. ¿Por qué un analizador automático no suele detectar un IDOR?
2. ¿Cuándo responderías 404 en lugar de 403?
3. Escribe la matriz de tres roles para una acción de tu dominio.

[← OWASP Top 10](01-owasp-top-10.md) · [Siguiente: APIs seguras →](03-apis.md)
