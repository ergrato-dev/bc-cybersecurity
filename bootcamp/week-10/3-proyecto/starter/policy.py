"""Política de permisos. Es el único lugar que decide. Completa los TODO."""

ALL_FIELDS = ("id", "titulo", "dueno", "estado", "nota_interna")


def can(user: dict, action: str, record: dict) -> bool:
    """user: {"nombre", "rol"}. action: "ver", "editar" o "eliminar"."""
    # TODO 1: aplica la tabla de reglas. Niega por defecto: rol y acción desconocidos.
    return True


def visible_fields(user: dict) -> tuple[str, ...]:
    # TODO 2: el cliente no ve nota_interna. Un rol desconocido no ve ningún campo.
    return ALL_FIELDS


def editable_fields(user: dict) -> set[str]:
    # TODO 3: según la tabla de campos. Un rol desconocido no edita ninguno.
    return set(ALL_FIELDS)
