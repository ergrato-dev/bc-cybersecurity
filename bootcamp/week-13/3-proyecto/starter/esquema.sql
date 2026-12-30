DROP TABLE IF EXISTS compras, autorizaciones, titulares;

CREATE TABLE titulares (
    id integer PRIMARY KEY,
    nombre text NOT NULL,
    correo text NOT NULL UNIQUE,
    nacimiento date NOT NULL,
    municipio text NOT NULL
);
COMMENT ON TABLE titulares IS 'Personas a las que se refieren los datos (Ley 1581 de 2012)';
COMMENT ON COLUMN titulares.id IS 'Identificador interno';
COMMENT ON COLUMN titulares.nombre IS 'Nombre de la persona. Dato personal';
COMMENT ON COLUMN titulares.correo IS 'Correo de contacto. Dato personal';
COMMENT ON COLUMN titulares.nacimiento IS 'Fecha de nacimiento. Cuasi-identificador: no se publica completa';
COMMENT ON COLUMN titulares.municipio IS 'Municipio de residencia. Cuasi-identificador';

CREATE TABLE autorizaciones (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titular_id integer NOT NULL REFERENCES titulares (id),
    finalidad text NOT NULL,
    version_texto text NOT NULL,
    otorgada timestamptz NOT NULL DEFAULT now(),
    revocada timestamptz
);
CREATE UNIQUE INDEX autorizacion_vigente ON autorizaciones (titular_id, finalidad) WHERE revocada IS NULL;
COMMENT ON TABLE autorizaciones IS 'Prueba de cada autorización de tratamiento';
COMMENT ON COLUMN autorizaciones.id IS 'Identificador de la autorización';
COMMENT ON COLUMN autorizaciones.titular_id IS 'Persona que autorizó';
COMMENT ON COLUMN autorizaciones.finalidad IS 'Para qué se autorizó: publicidad, soporte u otra declarada en la política';
COMMENT ON COLUMN autorizaciones.version_texto IS 'Versión de la política que leyó la persona';
COMMENT ON COLUMN autorizaciones.otorgada IS 'Cuándo autorizó';
COMMENT ON COLUMN autorizaciones.revocada IS 'Cuándo revocó; nulo si sigue vigente';

CREATE TABLE compras (
    id integer PRIMARY KEY,
    titular_id integer REFERENCES titulares (id),
    fecha date NOT NULL,
    concepto text NOT NULL,
    valor integer NOT NULL CHECK (valor > 0)
);
COMMENT ON TABLE compras IS 'Operaciones que se conservan por obligación contable';
COMMENT ON COLUMN compras.id IS 'Identificador de la compra';
COMMENT ON COLUMN compras.titular_id IS 'Quién compró; nulo si la persona pidió la supresión';
COMMENT ON COLUMN compras.fecha IS 'Fecha de la operación; define cuándo se elimina';
COMMENT ON COLUMN compras.concepto IS 'Qué se compró, sin datos de la persona';
COMMENT ON COLUMN compras.valor IS 'Valor en pesos colombianos';
