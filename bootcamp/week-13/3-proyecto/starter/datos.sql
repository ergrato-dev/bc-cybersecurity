INSERT INTO titulares (id, nombre, correo, nacimiento, municipio) VALUES
    (1, 'Ana Prueba', 'ana@example.com', '1994-03-12', 'Tunja'),
    (2, 'Luis Prueba', 'luis@example.com', '1991-07-01', 'Tunja'),
    (3, 'Marta Prueba', 'marta@example.com', '1998-11-23', 'Tunja'),
    (4, 'Pedro Prueba', 'pedro@example.com', '1990-01-05', 'Tunja'),
    (5, 'Rosa Prueba', 'rosa@example.com', '1999-12-31', 'Tunja'),
    (6, 'Iván Prueba', 'ivan@example.com', '1985-05-20', 'Tunja'),
    (7, 'Sara Prueba', 'sara@example.com', '1993-09-09', 'Nobsa');
INSERT INTO autorizaciones (titular_id, finalidad, version_texto, otorgada, revocada) VALUES
    (1, 'soporte', 'v1', '2026-01-10', NULL),
    (1, 'publicidad', 'v1', '2026-01-10', '2026-03-01'),
    (2, 'publicidad', 'v1', '2026-02-01', NULL),
    (7, 'publicidad', 'v2', '2026-05-15', NULL);
INSERT INTO compras (id, titular_id, fecha, concepto, valor) VALUES
    (1, 1, '2026-01-15', 'Servicio mensual', 45000),
    (2, 1, '2014-06-30', 'Servicio mensual', 30000),
    (3, 2, '2026-02-03', 'Accesorio', 80000);
