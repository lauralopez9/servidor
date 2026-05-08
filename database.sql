CREATE DATABASE IF NOT EXISTS inventario_tienda
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'inventario_user'@'localhost'
  IDENTIFIED BY 'inventario_pass';

GRANT ALL PRIVILEGES ON inventario_tienda.* TO 'inventario_user'@'localhost';

USE inventario_tienda;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS movimientos;
DROP TABLE IF EXISTS productos;
DROP TABLE IF EXISTS categorias;
DROP TABLE IF EXISTS usuarios;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(80) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  rol ENUM('admin', 'empleado') NOT NULL DEFAULT 'empleado',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE categorias (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL UNIQUE
);

CREATE TABLE productos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(150) NOT NULL,
  descripcion TEXT,
  precio DECIMAL(10, 2) NOT NULL DEFAULT 0,
  stock INT NOT NULL DEFAULT 0,
  categoria_id INT NOT NULL,
  proveedor VARCHAR(150),
  activo BOOLEAN NOT NULL DEFAULT TRUE,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT chk_productos_precio CHECK (precio >= 0),
  CONSTRAINT chk_productos_stock CHECK (stock >= 0),
  CONSTRAINT fk_productos_categorias
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);

CREATE TABLE movimientos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  producto_id INT NOT NULL,
  tipo_movimiento ENUM('entrada', 'salida') NOT NULL,
  cantidad INT NOT NULL,
  observacion VARCHAR(255),
  fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT chk_movimientos_cantidad CHECK (cantidad > 0),
  CONSTRAINT fk_movimientos_productos
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_productos_nombre ON productos(nombre);
CREATE INDEX idx_movimientos_fecha ON movimientos(fecha);

INSERT INTO usuarios (username, password_hash, rol) VALUES
  (
    'admin',
    'scrypt:32768:8:1$ewpGJSmCZ0VRozj7$b9f2ae14df76267891c13c0c2718aed34d53360188e5263e2b86f091ba76e09c136105472853100bd9ad22213573ee8189c57565582780fdf07d858cb4a84b32',
    'admin'
  ),
  (
    'empleado_demo',
    'scrypt:32768:8:1$a1whHapmX2UOh078$3fa72f7ec493e89a62b461009f9037880109018fb6c17992d9d93637449b087ecd763f4028502c1c7eefbc795a553a53335f7c1204dbeac1e947f22a3878ac79',
    'empleado'
  );

INSERT INTO categorias (nombre) VALUES
  ('Abarrotes'),
  ('Bebidas'),
  ('Aseo'),
  ('Lacteos'),
  ('Snacks'),
  ('Panaderia');

INSERT INTO productos
  (nombre, descripcion, precio, stock, categoria_id, proveedor)
VALUES
  ('Arroz Diana 500g', 'Arroz blanco empacado por libra', 2500.00, 20, 1, 'Distribuidora Central'),
  ('Aceite Premier 900ml', 'Aceite vegetal para cocina', 9800.00, 12, 1, 'Mayorista del Norte'),
  ('Azucar Manuelita 1kg', 'Azucar blanca refinada', 4200.00, 18, 1, 'Distribuidora Central'),
  ('Coca Cola 1.5L', 'Gaseosa familiar retornable', 6500.00, 10, 2, 'Bebidas del Valle'),
  ('Agua Cristal 600ml', 'Agua embotellada personal', 2200.00, 25, 2, 'Bebidas del Valle'),
  ('Jabon Rey 300g', 'Jabon azul multiusos', 3800.00, 6, 3, 'Aseo Total'),
  ('Detergente Ariel 500g', 'Detergente en polvo', 7200.00, 4, 3, 'Aseo Total'),
  ('Leche Entera 1L', 'Leche larga vida entera', 4800.00, 8, 4, 'Lacteos La Granja'),
  ('Yogurt Fresa 200ml', 'Yogurt personal sabor fresa', 2600.00, 3, 4, 'Lacteos La Granja'),
  ('Papas Margarita Natural', 'Paquete pequeno de papas', 3000.00, 15, 5, 'Snacks Colombia'),
  ('Galletas Festival', 'Galletas dulces personales', 1800.00, 30, 5, 'Snacks Colombia'),
  ('Pan Tajado Familiar', 'Pan tajado bolsa familiar', 6200.00, 5, 6, 'Panaderia Local');

INSERT INTO movimientos
  (producto_id, tipo_movimiento, cantidad, observacion, fecha)
VALUES
  (1, 'entrada', 20, 'Inventario inicial', '2026-05-08 08:00:00'),
  (2, 'entrada', 12, 'Inventario inicial', '2026-05-08 08:05:00'),
  (3, 'entrada', 18, 'Inventario inicial', '2026-05-08 08:10:00'),
  (4, 'entrada', 15, 'Compra al proveedor', '2026-05-08 09:00:00'),
  (4, 'salida', 5, 'Ventas del dia', '2026-05-08 16:30:00'),
  (5, 'entrada', 25, 'Inventario inicial', '2026-05-08 09:10:00'),
  (6, 'entrada', 8, 'Compra al proveedor', '2026-05-08 09:20:00'),
  (6, 'salida', 2, 'Venta en tienda', '2026-05-08 17:00:00'),
  (7, 'entrada', 6, 'Compra al proveedor', '2026-05-08 09:25:00'),
  (7, 'salida', 2, 'Venta en tienda', '2026-05-08 18:00:00'),
  (8, 'entrada', 10, 'Compra al proveedor', '2026-05-08 10:00:00'),
  (8, 'salida', 2, 'Venta en tienda', '2026-05-08 18:10:00'),
  (9, 'entrada', 5, 'Compra al proveedor', '2026-05-08 10:05:00'),
  (9, 'salida', 2, 'Venta en tienda', '2026-05-08 18:20:00'),
  (10, 'entrada', 15, 'Inventario inicial', '2026-05-08 10:10:00'),
  (11, 'entrada', 30, 'Inventario inicial', '2026-05-08 10:15:00'),
  (12, 'entrada', 7, 'Compra panaderia local', '2026-05-08 11:00:00'),
  (12, 'salida', 2, 'Venta en tienda', '2026-05-08 19:00:00');
