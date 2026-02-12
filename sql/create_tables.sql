-- Crear base de datos (ejecutar como superusuario)
-- CREATE DATABASE weather_db;

-- Tabla de dimensión: ciudades
CREATE TABLE IF NOT EXISTS dim_cities (
    city_id SERIAL PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL,
    country_code VARCHAR(10) NOT NULL,
    latitude DECIMAL(10, 6),
    longitude DECIMAL(10, 6),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(city_name, country_code)
);

-- Tabla de hechos: mediciones del clima
CREATE TABLE IF NOT EXISTS fact_weather (
    weather_id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES dim_cities(city_id),
    temperature DECIMAL(5, 2),           -- Celsius
    feels_like DECIMAL(5, 2),            -- Celsius
    temp_min DECIMAL(5, 2),              -- Celsius
    temp_max DECIMAL(5, 2),              -- Celsius
    pressure INTEGER,                     -- hPa
    humidity INTEGER,                     -- %
    wind_speed DECIMAL(5, 2),            -- m/s
    wind_direction INTEGER,              -- grados
    clouds_percentage INTEGER,           -- %
    weather_condition VARCHAR(50),       -- lluvia, nublado, etc.
    weather_description VARCHAR(200),
    visibility INTEGER,                  -- metros
    recorded_at TIMESTAMP NOT NULL,      -- fecha/hora de la medición
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para mejorar consultas
CREATE INDEX IF NOT EXISTS idx_weather_city ON fact_weather(city_id);
CREATE INDEX IF NOT EXISTS idx_weather_recorded ON fact_weather(recorded_at);
CREATE INDEX IF NOT EXISTS idx_weather_city_date ON fact_weather(city_id, recorded_at);
