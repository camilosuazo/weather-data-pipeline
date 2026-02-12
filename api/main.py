import sys
from pathlib import Path

# Agregar el directorio raiz al path para importar modulos del proyecto
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from datetime import datetime

from api.schemas import (
    CityWeather,
    WeatherSummary,
    TemperatureRecord,
    City,
    RefreshResponse,
)

# Importar funciones del pipeline existente
from src.extract.weather_api import extract_all_cities, generate_demo_data
from src.transform.clean_data import transform_weather_data, get_weather_summary
from config.settings import CITIES

app = FastAPI(
    title="Weather Dashboard API",
    description="API para el dashboard de clima de ciudades latinoamericanas",
    version="1.0.0",
)

# Configurar CORS para permitir requests desde React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cache en memoria para datos del clima (evita llamadas repetidas a la API/BD)
_weather_cache: dict = {
    "data": None,
    "last_update": None,
}


def get_weather_data(force_refresh: bool = False) -> list[dict]:
    """
    Obtiene datos del clima, usando cache si esta disponible.
    Intenta usar la BD primero, si falla usa datos demo.
    """
    global _weather_cache

    # Usar cache si existe y no se fuerza refresh
    if not force_refresh and _weather_cache["data"] is not None:
        return _weather_cache["data"]

    # Intentar obtener datos de la BD
    try:
        from src.load.database import query_latest_weather
        df = query_latest_weather()
        if not df.empty:
            data = df.to_dict("records")
            _weather_cache["data"] = data
            _weather_cache["last_update"] = datetime.now()
            return data
    except Exception as e:
        print(f"No se pudo conectar a la BD: {e}")

    # Fallback: usar datos demo
    raw_data = generate_demo_data()
    df = transform_weather_data(raw_data)
    data = df.to_dict("records")
    _weather_cache["data"] = data
    _weather_cache["last_update"] = datetime.now()
    return data


@app.get("/api/weather/current", response_model=list[CityWeather])
async def get_current_weather():
    """Obtiene el clima actual de todas las ciudades monitoreadas."""
    data = get_weather_data()

    result = []
    for record in data:
        result.append(CityWeather(
            city_name=record.get("city_name", ""),
            country_code=record.get("country_code", ""),
            temperature=record.get("temperature", 0),
            feels_like=record.get("feels_like"),
            temp_min=record.get("temp_min"),
            temp_max=record.get("temp_max"),
            humidity=int(record.get("humidity", 0)),
            pressure=record.get("pressure"),
            wind_speed=record.get("wind_speed"),
            wind_direction=record.get("wind_direction"),
            clouds_percentage=record.get("clouds_percentage"),
            weather_condition=record.get("weather_condition", "Unknown"),
            weather_description=record.get("weather_description", ""),
            visibility=record.get("visibility"),
            recorded_at=record.get("recorded_at", datetime.now()),
        ))

    return result


@app.get("/api/weather/history/{city}")
async def get_weather_history(
    city: str,
    days: int = Query(default=7, ge=1, le=30, description="Numero de dias de historial")
):
    """Obtiene el historial de temperatura de una ciudad."""
    try:
        from src.load.database import query_temperature_history
        df = query_temperature_history(city, days)

        if df.empty:
            return []

        return [
            TemperatureRecord(
                recorded_at=row["recorded_at"],
                temperature=row["temperature"],
                feels_like=row.get("feels_like"),
                humidity=row.get("humidity"),
            )
            for _, row in df.iterrows()
        ]
    except Exception as e:
        # Retornar lista vacia si no hay BD
        return []


@app.get("/api/weather/summary", response_model=WeatherSummary)
async def get_summary():
    """Obtiene estadisticas globales del clima."""
    import pandas as pd

    data = get_weather_data()

    if not data:
        raise HTTPException(status_code=404, detail="No hay datos disponibles")

    df = pd.DataFrame(data)
    summary = get_weather_summary(df)

    return WeatherSummary(**summary)


@app.get("/api/cities", response_model=list[City])
async def get_cities():
    """Obtiene la lista de ciudades monitoreadas."""
    return [City(name=c["name"], country=c["country"]) for c in CITIES]


@app.post("/api/weather/refresh", response_model=RefreshResponse)
async def refresh_weather():
    """Ejecuta el pipeline y obtiene datos frescos."""
    try:
        # Extraer datos frescos (modo demo si no hay API key)
        from config.settings import OPENWEATHER_API_KEY
        demo_mode = not OPENWEATHER_API_KEY

        raw_data = extract_all_cities(demo_mode=demo_mode)
        df = transform_weather_data(raw_data)

        # Intentar guardar en BD
        try:
            from src.load.database import load_weather_data
            load_weather_data(df)
        except Exception as e:
            print(f"No se pudo guardar en BD: {e}")

        # Actualizar cache
        global _weather_cache
        _weather_cache["data"] = df.to_dict("records")
        _weather_cache["last_update"] = datetime.now()

        return RefreshResponse(
            success=True,
            message="Datos actualizados correctamente",
            cities_updated=len(df),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health_check():
    """Endpoint de salud para verificar que la API esta funcionando."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "cache_available": _weather_cache["data"] is not None,
        "last_update": _weather_cache["last_update"].isoformat() if _weather_cache["last_update"] else None,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
