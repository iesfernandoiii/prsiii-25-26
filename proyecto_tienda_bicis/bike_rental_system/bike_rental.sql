-- Base de datos para el sistema de alquiler de bicicletas
-- bike_rental.sql

-- Tabla de configuración de la tienda
CREATE TABLE IF NOT EXISTS configuracion (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stock_total INTEGER NOT NULL DEFAULT 100,
    stock_disponible INTEGER NOT NULL DEFAULT 100,
    precio_hora DECIMAL(10,2) NOT NULL DEFAULT 5.00,
    precio_dia DECIMAL(10,2) NOT NULL DEFAULT 20.00,
    precio_semana DECIMAL(10,2) NOT NULL DEFAULT 60.00,
    descuento_familiar DECIMAL(5,2) NOT NULL DEFAULT 30.00,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    dni VARCHAR(20) UNIQUE NOT NULL,
    email VARCHAR(100),
    telefono VARCHAR(20),
    numero_tarjeta VARCHAR(20) NOT NULL,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de alquileres
CREATE TABLE IF NOT EXISTS alquileres (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    tipo_alquiler VARCHAR(20) NOT NULL, -- 'hora', 'dia', 'semana'
    cantidad_bicis INTEGER NOT NULL,
    es_familiar BOOLEAN DEFAULT FALSE,
    precio_unitario DECIMAL(10,2) NOT NULL,
    precio_total DECIMAL(10,2) NOT NULL,
    descuento_aplicado DECIMAL(10,2) DEFAULT 0.00,
    fecha_inicio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_fin TIMESTAMP,
    estado VARCHAR(20) DEFAULT 'activo', -- 'activo', 'devuelto', 'cancelado'
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

-- Tabla de facturas
CREATE TABLE IF NOT EXISTS facturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    alquiler_id INTEGER NOT NULL,
    numero_factura VARCHAR(50) UNIQUE NOT NULL,
    fecha_emision TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    importe_total DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (alquiler_id) REFERENCES alquileres(id)
);

-- Insertar configuración inicial
INSERT OR IGNORE INTO configuracion (id, stock_total, stock_disponible) 
VALUES (1, 100, 100);

-- Datos de prueba
INSERT OR IGNORE INTO clientes (nombre, apellidos, dni, email, telefono, numero_tarjeta) VALUES 
('Juan', 'Pérez García', '12345678A', 'juan@email.com', '600123456', '1234567890123456'),
('María', 'López Rodríguez', '87654321B', 'maria@email.com', '600654321', '6543210987654321'),
('Carlos', 'González Martín', '11223344C', 'carlos@email.com', '600112233', '1122334455667788');
