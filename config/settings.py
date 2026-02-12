import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5"

# Database Configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "weather_db"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

# Ciudades a monitorear (puedes agregar más)
CITIES = [
    {"name": "Santiago", "country": "CL"},
    {"name": "Buenos Aires", "country": "AR"},
    {"name": "Lima", "country": "PE"},
    {"name": "Bogota", "country": "CO"},
    {"name": "Mexico City", "country": "MX"},
]
