-- Tabla principal Agregado 
CREATE TABLE tramites_ddd (
    id VARCHAR(36) PRIMARY KEY, --UUID 
    estudiante_id INT NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    motivo TEXT NOT NULL,
    estado VARCHAR(20) NOT NULL,
    fecha_creacion TIMESTAMP NOT NULL
);

-- Tabla interna Agregado 
CREATE TABLE historial_tramites (
    id VARCHAR(36) PRIMARY KEY,
    tramite_id VARCHAR(36) NOT NULL,
    estado_anterior VARCHAR(20),
    estado_nuevo VARCHAR(20) NOT NULL,
    fecha_cambio TIMESTAMP NOT NULL,
    FOREIGN KEY (tramite_id) REFERENCES tramites_ddd(id) ON DELETE CASCADE
);