const API_BASE_URL = '/api';

export async function fetchCurrentWeather() {
  const response = await fetch(`${API_BASE_URL}/weather/current`);
  if (!response.ok) {
    throw new Error('Error al obtener datos del clima');
  }
  return response.json();
}

export async function fetchWeatherSummary() {
  const response = await fetch(`${API_BASE_URL}/weather/summary`);
  if (!response.ok) {
    throw new Error('Error al obtener resumen');
  }
  return response.json();
}

export async function fetchWeatherHistory(city, days = 7) {
  const response = await fetch(`${API_BASE_URL}/weather/history/${encodeURIComponent(city)}?days=${days}`);
  if (!response.ok) {
    throw new Error('Error al obtener historial');
  }
  return response.json();
}

export async function fetchCities() {
  const response = await fetch(`${API_BASE_URL}/cities`);
  if (!response.ok) {
    throw new Error('Error al obtener ciudades');
  }
  return response.json();
}

export async function refreshWeather() {
  const response = await fetch(`${API_BASE_URL}/weather/refresh`, {
    method: 'POST',
  });
  if (!response.ok) {
    throw new Error('Error al actualizar datos');
  }
  return response.json();
}
