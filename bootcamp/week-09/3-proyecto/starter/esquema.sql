DROP TABLE IF EXISTS registros, usuarios;

CREATE TABLE usuarios (
    nombre text PRIMARY KEY,
    clave_hash text
);
COMMENT ON TABLE usuarios IS 'Personas que pueden iniciar sesión';
COMMENT ON COLUMN usuarios.nombre IS 'Nombre único con el que inicia sesión';

CREATE TABLE registros (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo text NOT NULL,
    detalle text NOT NULL,
    autor text NOT NULL REFERENCES usuarios (nombre),
    publico boolean NOT NULL DEFAULT false
);
COMMENT ON COLUMN registros.id IS 'Identificador del registro';
COMMENT ON COLUMN registros.titulo IS 'Título visible en las listas';
