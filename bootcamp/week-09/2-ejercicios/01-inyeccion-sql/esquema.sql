-- Datos inventados. Se recrea cada vez que inicia la aplicación.
DROP TABLE IF EXISTS productos, usuarios;

CREATE TABLE productos (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre text NOT NULL,
    precio integer NOT NULL CHECK (precio >= 0),
    publicado boolean NOT NULL DEFAULT true
);
COMMENT ON TABLE productos IS 'Catálogo de la tienda de práctica';
COMMENT ON COLUMN productos.id IS 'Identificador del producto';
COMMENT ON COLUMN productos.nombre IS 'Nombre visible para el público';
COMMENT ON COLUMN productos.precio IS 'Precio en pesos colombianos, sin decimales';
COMMENT ON COLUMN productos.publicado IS 'false mientras el producto no se puede mostrar';

CREATE TABLE usuarios (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre text NOT NULL UNIQUE,
    clave_sha256 text NOT NULL
);
COMMENT ON TABLE usuarios IS 'Personas que administran la tienda de práctica';
COMMENT ON COLUMN usuarios.id IS 'Identificador del usuario';
COMMENT ON COLUMN usuarios.nombre IS 'Nombre con el que inicia sesión';
COMMENT ON COLUMN usuarios.clave_sha256 IS 'Inseguro a propósito: SHA-256 sin sal, para relacionarlo con la semana 04';

INSERT INTO productos (nombre, precio, publicado) VALUES
    ('Café de origen', 32000, true),
    ('Panela orgánica', 9000, true),
    ('Miel de D''Angelo', 25000, true),
    ('Lanzamiento secreto', 99000, false);
INSERT INTO usuarios (nombre, clave_sha256) VALUES
    ('admin', encode(sha256('dragon'), 'hex')),
    ('ana', encode(sha256('canta lento perro azul'), 'hex'));
