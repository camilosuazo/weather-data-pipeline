import streamlit as st
import requests
from datetime import datetime
from config.settings import OPENWEATHER_API_KEY, OPENWEATHER_BASE_URL, CITIES

st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

WEATHER_ICONS = {
    "Clear": "☀️",
    "Clouds": "☁️",
    "Rain": "🌧️",
    "Drizzle": "🌦️",
    "Thunderstorm": "⛈️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Fog": "🌫️",
    "Haze": "🌫️",
}


def get_weather(city_name: str, country_code: str) -> dict | None:
    """Obtiene el clima actual de una ciudad."""
    url = f"{OPENWEATHER_BASE_URL}/weather"
    params = {
        "q": f"{city_name},{country_code}",
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
        "lang": "es"
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return None


def display_weather_card(data: dict):
    """Muestra una tarjeta con información del clima."""
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    description = data["weather"][0]["description"].capitalize()
    condition = data["weather"][0]["main"]
    icon = WEATHER_ICONS.get(condition, "🌡️")

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 10px;
    ">
        <h2 style="margin: 0; color: white;">{icon} {city}, {country}</h2>
        <p style="font-size: 48px; margin: 10px 0; font-weight: bold;">{temp:.1f}°C</p>
        <p style="margin: 5px 0; font-size: 18px;">{description}</p>
        <hr style="border-color: rgba(255,255,255,0.3); margin: 15px 0;">
        <div style="display: flex; justify-content: space-around;">
            <div>
                <p style="margin: 0; font-size: 14px;">Sensacion</p>
                <p style="margin: 0; font-weight: bold;">{feels_like:.1f}°C</p>
            </div>
            <div>
                <p style="margin: 0; font-size: 14px;">Humedad</p>
                <p style="margin: 0; font-weight: bold;">{humidity}%</p>
            </div>
            <div>
                <p style="margin: 0; font-size: 14px;">Viento</p>
                <p style="margin: 0; font-weight: bold;">{wind} m/s</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def main():
    st.title("🌍 Weather Dashboard")
    st.markdown("Datos en tiempo real desde OpenWeatherMap API")

    st.divider()

    if st.button("🔄 Actualizar datos", type="primary"):
        st.cache_data.clear()

    cols = st.columns(3)

    for idx, city in enumerate(CITIES):
        with cols[idx % 3]:
            with st.spinner(f"Cargando {city['name']}..."):
                data = get_weather(city["name"], city["country"])
                if data:
                    display_weather_card(data)
                else:
                    st.error(f"Error al cargar {city['name']}")

    st.divider()
    st.caption(f"Ultima actualizacion: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
