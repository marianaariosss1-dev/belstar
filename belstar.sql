-- 1. Crear la base de datos si no existe
CREATE DATABASE IF NOT EXISTS belstar_db;

-- 2. Seleccionar la base de datos para usarla
USE belstar_db;

-- 3. Crear la tabla para los mensajes de contacto
CREATE TABLE IF NOT EXISTS contactos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL,
    mensaje TEXT NOT NULL,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);