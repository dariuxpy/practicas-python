-- =========================================
-- CREAR BASE DE DATOS
-- =========================================
CREATE DATABASE IF NOT EXISTS python_dario
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE python_dario;

-- =========================================
-- TABLA CATEGORIA
-- =========================================
CREATE TABLE Categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

-- =========================================
-- TABLA PRODUCTO
-- =========================================
CREATE TABLE Producto (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    id_categoria INT NOT NULL,
    precio_gs DECIMAL(10,2) NOT NULL CHECK (precio_gs >= 0),
    iva_porcentaje TINYINT NOT NULL CHECK (iva_porcentaje IN (0,5,10)),
    activo BOOLEAN NOT NULL DEFAULT TRUE,

    CONSTRAINT fk_producto_categoria
    FOREIGN KEY (id_categoria)
    REFERENCES Categoria(id_categoria)
    ON DELETE RESTRICT
    ON UPDATE CASCADE,

    INDEX idx_producto_categoria (id_categoria)
);

-- =========================================
-- TABLA INVENTARIO
-- =========================================
CREATE TABLE Inventario (
    id_producto INT PRIMARY KEY,
    cantidad INT NOT NULL DEFAULT 0 CHECK (cantidad >= 0),
    stock_minimo INT NOT NULL DEFAULT 0 CHECK (stock_minimo >= 0),

    CONSTRAINT fk_inventario_producto
    FOREIGN KEY (id_producto)
    REFERENCES Producto(id_producto)
    ON DELETE CASCADE
    ON UPDATE CASCADE
);

-- =========================================
-- TRIGGER: CREAR INVENTARIO AUTOMATICO
-- =========================================
DROP TRIGGER IF EXISTS after_insert_producto;

DELIMITER $$

CREATE TRIGGER after_insert_producto
AFTER INSERT ON Producto
FOR EACH ROW
BEGIN
    INSERT INTO Inventario (id_producto)
    VALUES (NEW.id_producto);
END$$

DELIMITER ;

-- =========================================
-- INSERTAR DATOS DE PRUEBA
-- =========================================
INSERT INTO Categoria (nombre) VALUES
('Panificados'),
('Bebidas'),
('Limpieza');

INSERT INTO Producto (nombre, id_categoria, precio_gs, iva_porcentaje)
VALUES
('Arroz 1kg', 1, 16000, 10),
('Azúcar 1kg', 1, 15000, 10),
('Gaseosa 2L', 2, 25000, 5),
('Pan (unidad)', 1, 2500, 0);

-- =========================================
-- ACTUALIZAR STOCK INICIAL
-- =========================================
UPDATE Inventario
SET cantidad = cantidad + 50,
    stock_minimo = 10
WHERE id_producto = 3;

-- =========================================
-- INSERTAR NUEVO PRODUCTO
-- =========================================
INSERT INTO Producto (nombre, id_categoria, precio_gs, iva_porcentaje)
VALUES ('PAN FELIPE', 1, 7000, 10);

-- =========================================
-- CARGAR STOCK DEL NUEVO PRODUCTO
-- =========================================
UPDATE Inventario
SET cantidad = 100,
    stock_minimo = 5
WHERE id_producto = LAST_INSERT_ID();

-- =========================================
-- ACTUALIZAR STOCK (Producto ID 3)
-- =========================================
UPDATE Inventario
SET cantidad = cantidad + 50
WHERE id_producto = 3;

-- =========================================
-- ACTUALIZAR PRECIO (Producto ID 1)
-- =========================================
UPDATE Producto
SET precio_gs = precio_gs + 1000
WHERE id_producto = 1;

-- =========================================
-- CREAR VISTA PROFESIONAL
-- =========================================
CREATE OR REPLACE VIEW vw_productos_stock AS
SELECT 
    p.id_producto,
    p.nombre AS producto,
    c.nombre AS categoria,
    p.precio_gs,
    p.iva_porcentaje,
    i.cantidad,
    i.stock_minimo,
    (i.cantidad <= i.stock_minimo) AS bajo_stock
FROM Producto p
JOIN Categoria c ON p.id_categoria = c.id_categoria
JOIN Inventario i ON p.id_producto = i.id_producto
WHERE p.activo = TRUE;

-- =========================================
-- CONSULTA GENERAL PROFESIONAL
-- =========================================
SELECT 
    c.nombre AS "CATEGORIA",
    p.nombre AS "PRODUCTO",
    i.cantidad AS "STOCK"
FROM Categoria c
JOIN Producto p ON c.id_categoria = p.id_categoria
JOIN Inventario i ON p.id_producto = i.id_producto;

-- =========================================
-- CONSULTAS DE VERIFICACION
-- =========================================
SELECT * FROM Categoria;
SELECT * FROM Producto;
SELECT * FROM Inventario;
SELECT * FROM vw_productos_stock;