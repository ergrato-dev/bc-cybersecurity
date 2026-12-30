DROP TABLE IF EXISTS auditoria, solicitudes, sesiones, usuarios;

CREATE TABLE usuarios (
    nombre text PRIMARY KEY,
    correo text NOT NULL,
    clave_hash text NOT NULL,
    rol text NOT NULL DEFAULT 'cliente' CHECK (rol IN ('cliente', 'admin'))
);
COMMENT ON TABLE usuarios IS 'Personas que usan el sistema';
COMMENT ON COLUMN usuarios.nombre IS 'Nombre único para entrar';
COMMENT ON COLUMN usuarios.correo IS 'Correo de contacto. Dato personal';
COMMENT ON COLUMN usuarios.clave_hash IS 'Hash de la clave; nunca la clave';
COMMENT ON COLUMN usuarios.rol IS 'cliente o admin; el admin ve todas las solicitudes';

CREATE TABLE sesiones (
    token text PRIMARY KEY,
    usuario text NOT NULL REFERENCES usuarios (nombre) ON DELETE CASCADE,
    vence timestamptz NOT NULL
);
COMMENT ON TABLE sesiones IS 'Sesiones abiertas';
COMMENT ON COLUMN sesiones.token IS 'Identificador de la sesión; debería guardarse su SHA-256';
COMMENT ON COLUMN sesiones.usuario IS 'Dueño de la sesión';
COMMENT ON COLUMN sesiones.vence IS 'Momento desde el que deja de servir';

CREATE TABLE solicitudes (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    dueno text NOT NULL REFERENCES usuarios (nombre),
    titulo text NOT NULL,
    estado text NOT NULL DEFAULT 'abierta' CHECK (estado IN ('abierta', 'cerrada'))
);
COMMENT ON TABLE solicitudes IS 'Solicitudes del dominio';
COMMENT ON COLUMN solicitudes.id IS 'Identificador consecutivo';
COMMENT ON COLUMN solicitudes.dueno IS 'Quien la creó';
COMMENT ON COLUMN solicitudes.titulo IS 'Texto escrito por el usuario; se escapa al mostrarlo';
COMMENT ON COLUMN solicitudes.estado IS 'abierta o cerrada';

CREATE TABLE auditoria (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    momento timestamptz NOT NULL DEFAULT now(),
    accion text NOT NULL,
    usuario text NOT NULL,
    permitido boolean NOT NULL,
    solicitud_id integer
);
COMMENT ON TABLE auditoria IS 'Decisiones de seguridad';
COMMENT ON COLUMN auditoria.id IS 'Identificador del evento';
COMMENT ON COLUMN auditoria.momento IS 'Cuándo ocurrió';
COMMENT ON COLUMN auditoria.accion IS 'login, ver u otra acción sobre una solicitud';
COMMENT ON COLUMN auditoria.usuario IS 'Nombre con el que se intentó; sin llave foránea porque puede no existir';
COMMENT ON COLUMN auditoria.permitido IS 'true si se autorizó';
COMMENT ON COLUMN auditoria.solicitud_id IS 'Solicitud pedida; nulo si no aplica';
