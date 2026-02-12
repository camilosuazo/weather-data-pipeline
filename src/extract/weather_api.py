import requests
import random
from datetime import datetime
from typing import Optional
from config.settings import OPENWEATHER_API_KEY, OPENWEATHER_BASE_URL, CITIES


def get_current_weather(city_name: str, country_code: str) -> Optional[dict]:
    """
    Obtiene el clima actual de una ciudad desde OpenWeatherMap API.

    Args:
        city_name: Nombre de la ciudad
        country_code: Código del país (ej: CL, AR, PE)

    Returns:
        Diccionario con datos del clima o None si hay error
    """
    url = f"{OPENWEATHER_BASE_URL}/weather"
    params = {
        "q": f"{city_name},{country_code}",
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",  # Celsius
        "lang": "es"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error al obtener clima de {city_name}: {e}")
        return None


def generate_demo_data() -> list[dict]:
    """
    Genera datos simulados para pruebas (cuando la API no está disponible).

    Returns:
        Lista de diccionarios con datos simulados
    """
    demo_cities = [
        {"name": "Santiago", "country": "CL", "lat": -33.45, "lon": -70.65, "base_temp": 18},
        {"name": "Buenos Aires", "country": "AR", "lat": -34.60, "lon": -58.38, "base_temp": 22},
        {"name": "Lima", "country": "PE", "lat": -12.04, "lon": -77.03, "base_temp": 20},
        {"name": "Bogota", "country": "CO", "lat": 4.71, "lon": -74.07, "base_temp": 14},
        {"name": "Mexico City", "country": "MX", "lat": 19.43, "lon": -99.13, "base_temp": 17},
    ]

    conditions = [
        {"main": "Clear", "description": "cielo despejado"},
        {"main": "Clouds", "description": "nubes dispersas"},
        {"main": "Clouds", "description": "parcialmente nublado"},
        {"main": "Rain", "description": "lluvia ligera"},
    ]

    weather_data = []
    timestamp = int(datetime.now().timestamp())

    for city in demo_cities:
        temp = city["base_temp"] + random.uniform(-3, 5)
        condition = random.choice(conditions)

        data = {
            "coord": {"lon": city["lon"], "lat": city["lat"]},
            "weather": [condition],
            "main": {
                "temp": round(temp, 1),
                "feels_like": round(temp + random.uniform(-2, 2), 1),
                "temp_min": round(temp - random.uniform(1, 3), 1),
                "temp_max": round(temp + random.uniform(1, 4), 1),
                "pressure": random.randint(1010, 1025),
                "humidity": random.randint(40, 85),
            },
            "visibility": random.randint(8000, 10000),
            "wind": {
                "speed": round(random.uniform(1, 8), 1),
                "deg": random.randint(0, 360),
            },
            "clouds": {"all": random.randint(0, 80)},
            "dt": timestamp,
            "sys": {"country": city["country"]},
            "name": city["name"],
        }
        weather_data.append(data)

    return weather_data


def extract_all_cities(demo_mode: bool = False) -> list[dict]:
    """
    Extrae datos del clima para todas las ciudades configuradas.

    Args:
        demo_mode: Si es True, usa datos simulados en lugar de la API

    Returns:
        Lista de diccionarios con datos del clima
    """
    if demo_mode:
        print("Modo DEMO: usando datos simulados")
        data = generate_demo_data()
        print(f"Generados datos para {len(data)} ciudades")
        return data

    weather_data = []

    for city in CITIES:
        print(f"Extrayendo datos de {city['name']}...")
        data = get_current_weather(city["name"], city["country"])
        if data:
            weather_data.append(data)

    print(f"Extracción completada: {len(weather_data)} ciudades")
    return weather_data


if __name__ == "__main__":
    # Test de extracción
    data = extract_all_cities()
    for item in data:
        print(f"{item['name']}: {item['main']['temp']}°C")
