INSERT INTO usuarios (nombre, rol) VALUES
    ('ana', 'cliente'), ('luis', 'cliente'), ('eva', 'empleado'), ('jefa', 'admin'), ('raro', 'practicante');
-- Tokens de práctica: token-ana, token-luis… Uno real es aleatorio: secrets.token_urlsafe(32).
INSERT INTO sesiones (token_sha256, usuario, vence)
    SELECT encode(sha256(convert_to('token-' || nombre, 'UTF8')), 'hex'), nombre, now() + interval '1 hour' FROM usuarios;
INSERT INTO sesiones (token_sha256, usuario, vence)
    VALUES (encode(sha256('token-vencido'), 'hex'), 'jefa', now() - interval '1 minute');
INSERT INTO registros (id, titulo, dueno, estado, nota_interna) VALUES
    (1, 'Solicitud de Ana', 'ana', 'abierto', 'revisar pago'),
    (2, 'Solicitud cerrada de Ana', 'ana', 'cerrado', ''),
    (3, 'Solicitud de Luis', 'luis', 'abierto', 'cliente dificil');
