import psycopg2
from psycopg2.extras import execute_values
import pandas as pd
from typing import Optional
from config.settings import DB_CONFIG


def get_connection():
    """Crea una conexión a PostgreSQL."""
    return psycopg2.connect(**DB_CONFIG)


def create_tables():
    """Crea las tablas si no existen."""
    with open("sql/create_tables.sql", "r") as f:
        sql = f.read()

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()
        print("Tablas creadas exitosamente")
    finally:
        conn.close()


def get_or_create_city(cur, city_name: str, country_code: str,
                       latitude: float, longitude: float) -> int:
    """
    Obtiene el ID de una ciudad o la crea si no existe.

    Returns:
        city_id
    """
    # Buscar ciudad existente
    cur.execute(
        "SELECT city_id FROM dim_cities WHERE city_name = %s AND country_code = %s",
        (city_name, country_code)
    )
    result = cur.fetchone()

    if result:
        return result[0]

    # Crear nueva ciudad
    cur.execute(
        """
        INSERT INTO dim_cities (city_name, country_code, latitude, longitude)
        VALUES (%s, %s, %s, %s)
        RETURNING city_id
        """,
        (city_name, country_code, latitude, longitude)
    )
    return cur.fetchone()[0]


def load_weather_data(df: pd.DataFrame) -> int:
    """
    Carga los datos del clima a PostgreSQL.

    Args:
        df: DataFrame con datos transformados

    Returns:
        Número de registros insertados
    """
    if df.empty:
        print("No hay datos para cargar")
        return 0

    conn = get_connection()
    inserted = 0

    try:
        with conn.cursor() as cur:
            for _, row in df.iterrows():
                # Obtener o crear ciudad
                city_id = get_or_create_city(
                    cur,
                    row["city_name"],
                    row["country_code"],
                    row["latitude"],
                    row["longitude"]
                )

                # Insertar medición
                cur.execute(
                    """
                    INSERT INTO fact_weather (
                        city_id, temperature, feels_like, temp_min, temp_max,
                        pressure, humidity, wind_speed, wind_direction,
                        clouds_percentage, weather_condition, weather_description,
                        visibility, recorded_at
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                    )
                    """,
                    (
                        city_id, row["temperature"], row["feels_like"],
                        row["temp_min"], row["temp_max"], row["pressure"],
                        row["humidity"], row["wind_speed"], row["wind_direction"],
                        row["clouds_percentage"], row["weather_condition"],
                        row["weather_description"], row["visibility"],
                        row["recorded_at"]
                    )
                )
                inserted += 1

        conn.commit()
        print(f"Cargados {inserted} registros a la base de datos")

    finally:
        conn.close()

    return inserted


def query_latest_weather() -> pd.DataFrame:
    """Consulta el clima más reciente de cada ciudad."""
    query = """
        SELECT
            c.city_name,
            c.country_code,
            w.temperature,
            w.humidity,
            w.weather_description,
            w.recorded_at
        FROM fact_weather w
        JOIN dim_cities c ON w.city_id = c.city_id
        WHERE w.recorded_at = (
            SELECT MAX(recorded_at)
            FROM fact_weather w2
            WHERE w2.city_id = w.city_id
        )
        ORDER BY w.temperature DESC
    """

    conn = get_connection()
    try:
        df = pd.read_sql(query, conn)
        return df
    finally:
        conn.close()


def query_temperature_history(city_name: str, days: int = 7) -> pd.DataFrame:
    """Consulta el historial de temperatura de una ciudad."""
    query = """
        SELECT
            w.recorded_at,
            w.temperature,
            w.feels_like,
            w.humidity
        FROM fact_weather w
        JOIN dim_cities c ON w.city_id = c.city_id
        WHERE c.city_name = %s
          AND w.recorded_at >= NOW() - INTERVAL '%s days'
        ORDER BY w.recorded_at
    """

    conn = get_connection()
    try:
        df = pd.read_sql(query, conn, params=(city_name, days))
        return df
    finally:
        conn.close()
