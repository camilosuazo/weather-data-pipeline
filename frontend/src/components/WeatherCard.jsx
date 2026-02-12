import { Sun, Cloud, CloudRain, CloudSnow, Wind, Droplets, Thermometer } from 'lucide-react';

const weatherIcons = {
  Clear: Sun,
  Clouds: Cloud,
  Rain: CloudRain,
  Drizzle: CloudRain,
  Snow: CloudSnow,
  default: Cloud,
};

function getTemperatureColor(temp) {
  if (temp >= 30) return '#ef4444';
  if (temp >= 25) return '#f59e0b';
  if (temp >= 20) return '#eab308';
  if (temp >= 15) return '#22c55e';
  if (temp >= 10) return '#06b6d4';
  return '#3b82f6';
}

export default function WeatherCard({ data }) {
  const IconComponent = weatherIcons[data.weather_condition] || weatherIcons.default;
  const tempColor = getTemperatureColor(data.temperature);

  return (
    <div className="weather-card">
      <div className="weather-card-header">
        <div className="weather-card-location">
          <h3>{data.city_name}</h3>
          <span>{data.country_code}</span>
        </div>
        <div className="weather-card-icon">
          <IconComponent size={28} />
        </div>
      </div>

      <div className="weather-card-temp">
        <span className="temp-value" style={{ color: tempColor }}>
          {Math.round(data.temperature)}
        </span>
        <span className="temp-unit">°C</span>
      </div>

      <p className="weather-card-condition">{data.weather_description}</p>

      <div className="weather-card-details">
        <div className="weather-detail">
          <div className="weather-detail-icon">
            <Thermometer />
          </div>
          <div className="weather-detail-value">
            {data.feels_like ? Math.round(data.feels_like) : '-'}°
          </div>
          <div className="weather-detail-label">Sensacion</div>
        </div>

        <div className="weather-detail">
          <div className="weather-detail-icon">
            <Droplets />
          </div>
          <div className="weather-detail-value">{data.humidity}%</div>
          <div className="weather-detail-label">Humedad</div>
        </div>

        <div className="weather-detail">
          <div className="weather-detail-icon">
            <Wind />
          </div>
          <div className="weather-detail-value">
            {data.wind_speed ? data.wind_speed.toFixed(1) : '-'}
          </div>
          <div className="weather-detail-label">Viento m/s</div>
        </div>
      </div>
    </div>
  );
}
