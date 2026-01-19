-- Tabla para almacenar las lecturas de los sensores
CREATE TABLE IF NOT EXISTS sensor_readings (
    id SERIAL PRIMARY KEY,
    sensor_id VARCHAR(50),
    city VARCHAR(100),
    timestamp TIMESTAMP,
    co2 DOUBLE PRECISION,
    temperature DOUBLE PRECISION,
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);