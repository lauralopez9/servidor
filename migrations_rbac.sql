USE inventario_tienda;

ALTER TABLE usuarios
  ADD COLUMN rol ENUM('admin', 'empleado') NOT NULL DEFAULT 'empleado'
  AFTER password_hash;

UPDATE usuarios
SET rol = 'admin'
WHERE username = 'admin';

SELECT id, username, rol, created_at
FROM usuarios;
