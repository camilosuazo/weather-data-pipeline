import { useState, useEffect } from 'react';
import { AlertCircle, Cloud } from 'lucide-react';
import Header from './components/Header';
import WeatherCard from './components/WeatherCard';
import StatsPanel from './components/StatsPanel';
import TemperatureChart from './components/TemperatureChart';
import { fetchCurrentWeather, fetchWeatherSummary, refreshWeather } from './services/api';

export default function App() {
  const [weatherData, setWeatherData] = useState([]);
  const [summary, setSummary] = useState(null);
  const [lastUpdate, setLastUpdate] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const [error, setError] = useState(null);

  const loadData = async () => {
    try {
      setError(null);
      const [weather, summaryData] = await Promise.all([
        fetchCurrentWeather(),
        fetchWeatherSummary(),
      ]);
      setWeatherData(weather);
      setSummary(summaryData);
      setLastUpdate(new Date());
    } catch (err) {
      console.error('Error loading data:', err);
      setError('No se pudieron cargar los datos del clima');
    } finally {
      setIsLoading(false);
    }
  };

  const handleRefresh = async () => {
    setIsRefreshing(true);
    try {
      await refreshWeather();
      await loadData();
    } catch (err) {
      console.error('Error refreshing:', err);
      setError('Error al actualizar los datos');
    } finally {
      setIsRefreshing(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  if (isLoading) {
    return (
      <div className="app">
        <div className="loading-container">
          <div className="loading-spinner"></div>
          <p className="loading-text">Cargando datos del clima...</p>
        </div>
      </div>
    );
  }

  if (error && weatherData.length === 0) {
    return (
      <div className="app">
        <Header
          lastUpdate={lastUpdate}
          onRefresh={handleRefresh}
          isLoading={isRefreshing}
        />
        <div className="error-container">
          <AlertCircle />
          <h3>Error al cargar datos</h3>
          <p>{error}</p>
          <button className="refresh-btn" onClick={handleRefresh}>
            Reintentar
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <Header
        lastUpdate={lastUpdate}
        onRefresh={handleRefresh}
        isLoading={isRefreshing}
      />

      <main className="main-content">
        <StatsPanel summary={summary} />

        <section>
          <div className="section-title">
            <Cloud size={16} />
            <span>Clima por Ciudad</span>
          </div>
          <div className="weather-grid">
            {weatherData.map((city, index) => (
              <WeatherCard key={city.city_name || index} data={city} />
            ))}
          </div>
        </section>

        <TemperatureChart weatherData={weatherData} />
      </main>
    </div>
  );
}
