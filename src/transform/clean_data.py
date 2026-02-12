import pandas as pd
from datetime import datetime
from typing import Optional


def transform_weather_data(raw_data: list[dict]) -> pd.DataFrame:
    """
    Transforma los datos crudos de la API a un DataFrame limpio.

    Args:
        raw_data: Lista de respuestas de la API de OpenWeatherMap

    Returns:
        DataFrame con datos limpios y estructurados
    """
    if not raw_data:
        return pd.DataFrame()

    transformed = []

    for data in raw_data:
        record = {
            # Información de la ciudad
            "city_name": data.get("name"),
            "country_code": data.get("sys", {}).get("country"),
            "latitude": data.get("coord", {}).get("lat"),
            "longitude": data.get("coord", {}).get("lon"),

            # Temperaturas
            "temperature": data.get("main", {}).get("temp"),
            "feels_like": data.get("main", {}).get("feels_like"),
            "temp_min": data.get("main", {}).get("temp_min"),
            "temp_max": data.get("main", {}).get("temp_max"),

            # Otras métricas
            "pressure": data.get("main", {}).get("pressure"),
            "humidity": data.get("main", {}).get("humidity"),
            "wind_speed": data.get("wind", {}).get("speed"),
            "wind_direction": data.get("wind", {}).get("deg"),
            "clouds_percentage": data.get("clouds", {}).get("all"),
            "visibility": data.get("visibility"),

            # Condición del clima
            "weather_condition": data.get("weather", [{}])[0].get("main"),
            "weather_description": data.get("weather", [{}])[0].get("description"),

            # Timestamp
            "recorded_at": datetime.fromtimestamp(data.get("dt", 0)),
        }
        transformed.append(record)

    df = pd.DataFrame(transformed)
    df = clean_dataframe(df)

    return df


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y valida el DataFrame.

    Args:
        df: DataFrame con datos transformados

    Returns:
        DataFrame limpio
    """
    # Eliminar filas con ciudad nula
    df = df.dropna(subset=["city_name"])

    # Convertir tipos de datos
    numeric_cols = ["temperature", "feels_like", "temp_min", "temp_max",
                    "pressure", "humidity", "wind_speed", "wind_direction",
                    "clouds_percentage", "visibility"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Limpiar strings
    string_cols = ["city_name", "country_code", "weather_condition", "weather_description"]
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].str.strip()

    return df


def get_weather_summary(df: pd.DataFrame) -> dict:
    """
    Genera un resumen estadístico de los datos del clima.

    Args:
        df: DataFrame con datos del clima

    Returns:
        Diccionario con estadísticas
    """
    if df.empty:
        return {}

    return {
        "total_cities": len(df),
        "avg_temperature": round(df["temperature"].mean(), 2),
        "max_temperature": df["temperature"].max(),
        "min_temperature": df["temperature"].min(),
        "avg_humidity": round(df["humidity"].mean(), 2),
        "hottest_city": df.loc[df["temperature"].idxmax(), "city_name"],
        "coldest_city": df.loc[df["temperature"].idxmin(), "city_name"],
    }
