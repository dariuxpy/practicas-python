CREATE DATABASE IF NOT EXISTS python_dario
   DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE python_dario;


use python_dario
CREATE TABLE Categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Producto (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    id_categoria INT NOT NULL,
    precio_gs INT NOT NULL CHECK(precio_gs >= 0),
    iva_porcentaje SMALLINT NOT NULL CHECK (iva_porcentaje IN (0,5,10)),
    CONSTRAINT fk_producto_categoria FOREIGN KEY (id_categoria)
    REFERENCES Categoria(id_categoria)
    ON DELETE RESTRICT
    ON UPDATE CASCADE
);

CREATE TABLE Inventario (
    id_producto INT PRIMARY KEY,
    cantidad INT NOT NULL DEFAULT 0 CHECK (cantidad >= 0),
    stock_minimo INT NOT NULL DEFAULT 0 CHECK (stock_minimo >= 0),
    CONSTRAINT fk_inventario_prodcuto FOREIGN KEY (id_producto)
    REFERENCES Producto(id_producto)
    ON DELETE CASCADE
    ON UPDATE CASCADE
);