DROP TABLE IF EXISTS auditoria, registros, sesiones, usuarios;

CREATE TABLE usuarios (
    nombre text PRIMARY KEY,
    rol text NOT NULL
);
COMMENT ON TABLE usuarios IS 'Personas que usan la API';
COMMENT ON COLUMN usuarios.nombre IS 'Nombre único de la persona';
COMMENT ON COLUMN usuarios.rol IS 'cliente, empleado o admin; cualquier otro valor no tiene permisos';

CREATE TABLE sesiones (
    token_sha256 text PRIMARY KEY,
    usuario text NOT NULL REFERENCES usuarios (nombre) ON DELETE CASCADE,
    vence timestamptz NOT NULL
);
COMMENT ON TABLE sesiones IS 'Sesiones abiertas';
COMMENT ON COLUMN sesiones.token_sha256 IS 'SHA-256 del token; el token es aleatorio y no se guarda';
COMMENT ON COLUMN sesiones.usuario IS 'Dueño de la sesión';
COMMENT ON COLUMN sesiones.vence IS 'Momento desde el que la sesión deja de servir';

CREATE TABLE registros (
    id integer PRIMARY KEY,
    titulo text NOT NULL,
    dueno text NOT NULL REFERENCES usuarios (nombre),
    estado text NOT NULL CHECK (estado IN ('abierto', 'cerrado')),
    nota_interna text NOT NULL DEFAULT ''
);
COMMENT ON TABLE registros IS 'Registros del dominio';
COMMENT ON COLUMN registros.id IS 'Identificador del registro';
COMMENT ON COLUMN registros.titulo IS 'Texto visible para el dueño';
COMMENT ON COLUMN registros.dueno IS 'Cliente al que pertenece';
COMMENT ON COLUMN registros.estado IS 'abierto o cerrado; el cliente solo edita los abiertos';
COMMENT ON COLUMN registros.nota_interna IS 'Comentario del personal; el cliente no lo ve';

CREATE TABLE auditoria (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    momento timestamptz NOT NULL DEFAULT now(),
    usuario text NOT NULL,
    accion text NOT NULL,
    registro_id integer NOT NULL,
    permitido boolean NOT NULL
);
COMMENT ON TABLE auditoria IS 'Decisiones de acceso sobre registros';
COMMENT ON COLUMN auditoria.id IS 'Identificador del evento';
COMMENT ON COLUMN auditoria.momento IS 'Cuándo se decidió';
COMMENT ON COLUMN auditoria.usuario IS 'Quién lo pidió; sin llave foránea para conservar el historial';
COMMENT ON COLUMN auditoria.accion IS 'ver, editar o eliminar';
COMMENT ON COLUMN auditoria.registro_id IS 'Registro pedido; puede haber sido eliminado después';
COMMENT ON COLUMN auditoria.permitido IS 'true si se autorizó';
