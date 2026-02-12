from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class CityWeather(BaseModel):
    """Datos del clima actual de una ciudad."""
    city_name: str
    country_code: str
    temperature: float
    feels_like: Optional[float] = None
    temp_min: Optional[float] = None
    temp_max: Optional[float] = None
    humidity: int
    pressure: Optional[int] = None
    wind_speed: Optional[float] = None
    wind_direction: Optional[int] = None
    clouds_percentage: Optional[int] = None
    weather_condition: str
    weather_description: str
    visibility: Optional[int] = None
    recorded_at: datetime


class WeatherSummary(BaseModel):
    """Estadisticas agregadas del clima."""
    total_cities: int
    avg_temperature: float
    max_temperature: float
    min_temperature: float
    avg_humidity: float
    hottest_city: str
    coldest_city: str


class TemperatureRecord(BaseModel):
    """Registro historico de temperatura."""
    recorded_at: datetime
    temperature: float
    feels_like: Optional[float] = None
    humidity: Optional[int] = None


class City(BaseModel):
    """Informacion de una ciudad monitoreada."""
    name: str
    country: str


class RefreshResponse(BaseModel):
    """Respuesta del endpoint de refresh."""
    success: bool
    message: str
    cities_updated: int
