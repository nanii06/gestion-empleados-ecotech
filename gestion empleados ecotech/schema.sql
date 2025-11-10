-- MySQL schema for EcoTech ES2
-- Safe defaults
SET NAMES utf8mb4;
SET time_zone = '+00:00';
SET FOREIGN_KEY_CHECKS=0;

CREATE DATABASE IF NOT EXISTS ecotech_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE ecotech_db;

-- USERS for app auth/authorization
CREATE TABLE IF NOT EXISTS usuarios (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash VARBINARY(60) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  role ENUM('admin', 'hr', 'user') NOT NULL DEFAULT 'user',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- DEPARTMENTS
CREATE TABLE IF NOT EXISTS departamentos (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL UNIQUE,
  gerente_id BIGINT UNSIGNED NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_departamentos_gerente FOREIGN KEY (gerente_id) REFERENCES empleados(id) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB;

-- EMPLOYEES
CREATE TABLE IF NOT EXISTS empleados (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  direccion VARCHAR(200),
  telefono VARCHAR(30),
  email VARCHAR(120) UNIQUE,
  fecha_inicio DATE NOT NULL,
  salario DECIMAL(12,2) NOT NULL CHECK (salario >= 0),
  departamento_id BIGINT UNSIGNED NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_empleados_departamento FOREIGN KEY (departamento_id) REFERENCES departamentos(id) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB;

-- PROYECTS
CREATE TABLE IF NOT EXISTS proyectos (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(150) NOT NULL UNIQUE,
  descripcion TEXT,
  fecha_inicio DATE NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- EMPLOYEE <-> PROJECT (many-to-many)
CREATE TABLE IF NOT EXISTS empleado_proyecto (
  empleado_id BIGINT UNSIGNED NOT NULL,
  proyecto_id BIGINT UNSIGNED NOT NULL,
  rol_en_proyecto VARCHAR(80) DEFAULT 'Miembro',
  asignado_desde DATE NOT NULL DEFAULT (CURRENT_DATE),
  PRIMARY KEY (empleado_id, proyecto_id),
  CONSTRAINT fk_ep_empleado FOREIGN KEY (empleado_id) REFERENCES empleados(id) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_ep_proyecto FOREIGN KEY (proyecto_id) REFERENCES proyectos(id) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

-- TIME ENTRIES
CREATE TABLE IF NOT EXISTS registros_tiempo (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  empleado_id BIGINT UNSIGNED NOT NULL,
  proyecto_id BIGINT UNSIGNED NOT NULL,
  fecha DATE NOT NULL,
  horas DECIMAL(5,2) NOT NULL CHECK (horas > 0),
  descripcion VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_rt_empleado FOREIGN KEY (empleado_id) REFERENCES empleados(id) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_rt_proyecto FOREIGN KEY (proyecto_id) REFERENCES proyectos(id) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

SET FOREIGN_KEY_CHECKS=1;

-- Sample minimal data
INSERT IGNORE INTO usuarios(username, password_hash, email, role) VALUES ('admin', REPEAT(0x00,60), 'admin@example.com', 'admin');
INSERT IGNORE INTO departamentos(nombre) VALUES ('Desarrollo Sostenible'), ('I+D'), ('Ventas'), ('RRHH');

