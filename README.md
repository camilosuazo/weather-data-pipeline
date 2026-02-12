# Weather Data Pipeline & Dashboard

Sistema completo de ingenieria de datos para recoleccion, procesamiento y visualizacion de datos meteorologicos en tiempo real de ciudades latinoamericanas.

---

## Tabla de Contenidos

1. [Descripcion General](#descripcion-general)
2. [Arquitectura del Sistema](#arquitectura-del-sistema)
3. [Stack Tecnologico](#stack-tecnologico)
4. [Estructura del Proyecto](#estructura-del-proyecto)
5. [Modelo de Datos](#modelo-de-datos)
6. [Pipeline ETL](#pipeline-etl)
7. [API REST](#api-rest)
8. [Frontend React](#frontend-react)
9. [Instalacion y Configuracion](#instalacion-y-configuracion)
10. [Uso del Sistema](#uso-del-sistema)
11. [Endpoints de la API](#endpoints-de-la-api)
12. [Componentes del Frontend](#componentes-del-frontend)

---

## Descripcion General

Este proyecto implementa un **pipeline ETL (Extract, Transform, Load)** completo que:

1. **Extrae** datos meteorologicos en tiempo real desde la API de OpenWeatherMap
2. **Transforma** y limpia los datos crudos en un formato estructurado
3. **Carga** los datos procesados en una base de datos PostgreSQL
4. **Visualiza** la informacion a traves de un dashboard web moderno

### Ciudades Monitoreadas

| Ciudad | Pais | Codigo |
|--------|------|--------|
| Santiago | Chile | CL |
| Buenos Aires | Argentina | AR |
| Lima | Peru | PE |
| Bogota | Colombia | CO |
| Mexico City | Mexico | MX |

### Caracteristicas Principales

- Extraccion de datos en tiempo real desde OpenWeatherMap API
- Pipeline ETL modular y extensible
- Almacenamiento en base de datos relacional con modelo dimensional
- API REST con FastAPI para consumo de datos
- Dashboard React con tema dark mode
- Dashboard alternativo con Streamlit
- Modo demo para pruebas sin API key
- Sistema de cache en memoria para optimizar rendimiento

---

## Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           ARQUITECTURA DEL SISTEMA                          │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│              │     │              │     │              │     │              │
│ OpenWeather  │────▶│   EXTRACT    │────▶│  TRANSFORM   │────▶│    LOAD      │
│     API      │     │              │     │              │     │              │
│              │     │ weather_api  │     │ clean_data   │     │  database    │
└──────────────┘     └──────────────┘     └──────────────┘     └──────┬───────┘
                                                                      │
                                                                      ▼
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│              │     │              │     │              │     │              │
│    React     │◀────│   FastAPI    │◀────│    Cache     │◀────│  PostgreSQL  │
│  Dashboard   │     │     API      │     │  (memoria)   │     │              │
│              │     │              │     │              │     │              │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
       │
       │  Alternativa
       ▼
┌──────────────┐
│              │
│  Streamlit   │
│  Dashboard   │
│              │
└──────────────┘
```

### Flujo de Datos

1. **Extraccion**: El modulo `weather_api.py` realiza peticiones HTTP a la API de OpenWeatherMap para cada ciudad configurada

2. **Transformacion**: El modulo `clean_data.py` convierte los datos JSON crudos en un DataFrame de Pandas estructurado, aplicando limpieza y validacion

3. **Carga**: El modulo `database.py` persiste los datos en PostgreSQL usando un modelo dimensional (tablas de dimension y hechos)

4. **Servicio**: La API FastAPI expone endpoints REST que consultan la base de datos o el cache en memoria

5. **Visualizacion**: El frontend React consume la API y renderiza los datos en un dashboard interactivo

---

## Stack Tecnologico

### Backend - Pipeline ETL

| Tecnologia | Version | Proposito |
|------------|---------|-----------|
| **Python** | 3.11+ | Lenguaje principal |
| **Pandas** | 2.1.4 | Manipulacion y analisis de datos |
| **Requests** | 2.31.0 | Cliente HTTP para consumir APIs |
| **Psycopg2** | 2.9.9 | Driver PostgreSQL para Python |
| **python-dotenv** | 1.0.0 | Gestion de variables de entorno |

### Backend - API REST

| Tecnologia | Version | Proposito |
|------------|---------|-----------|
| **FastAPI** | 0.109.0 | Framework web asincrono de alto rendimiento |
| **Uvicorn** | 0.27.0 | Servidor ASGI para FastAPI |
| **Pydantic** | 2.x | Validacion de datos y serializacion |

### Frontend - Dashboard React

| Tecnologia | Version | Proposito |
|------------|---------|-----------|
| **React** | 18.2.0 | Biblioteca UI basada en componentes |
| **Vite** | 5.0.12 | Build tool y dev server ultrarapido |
| **Recharts** | 2.10.4 | Graficos y visualizaciones |
| **Lucide React** | 0.312.0 | Iconos SVG optimizados |

### Frontend - Dashboard Alternativo

| Tecnologia | Version | Proposito |
|------------|---------|-----------|
| **Streamlit** | 1.29.0 | Framework para dashboards rapidos |

### Base de Datos

| Tecnologia | Proposito |
|------------|-----------|
| **PostgreSQL** | Base de datos relacional principal |

### Visualizacion (Pipeline)

| Tecnologia | Version | Proposito |
|------------|---------|-----------|
| **Matplotlib** | 3.8.2 | Graficos estaticos |
| **Plotly** | 5.18.0 | Graficos interactivos |

### Servicios Externos

| Servicio | Proposito |
|----------|-----------|
| **OpenWeatherMap API** | Fuente de datos meteorologicos |

---

## Estructura del Proyecto

```
proyecto-data-engineer/
│
├── api/                              # API REST con FastAPI
│   ├── __init__.py                   # Modulo Python
│   ├── main.py                       # Aplicacion FastAPI y endpoints
│   ├── schemas.py                    # Modelos Pydantic para validacion
│   └── requirements.txt              # Dependencias de la API
│
├── frontend/                         # Dashboard React
│   ├── index.html                    # HTML principal
│   ├── package.json                  # Dependencias npm
│   ├── vite.config.js                # Configuracion de Vite
│   └── src/
│       ├── main.jsx                  # Entry point de React
│       ├── App.jsx                   # Componente principal
│       ├── index.css                 # Estilos globales (dark mode)
│       ├── components/
│       │   ├── Header.jsx            # Encabezado con refresh
│       │   ├── WeatherCard.jsx       # Tarjeta de clima por ciudad
│       │   ├── StatsPanel.jsx        # Panel de estadisticas
│       │   └── TemperatureChart.jsx  # Grafico de temperaturas
│       └── services/
│           └── api.js                # Cliente HTTP para la API
│
├── src/                              # Pipeline ETL
│   ├── __init__.py
│   ├── extract/                      # Modulo de extraccion
│   │   ├── __init__.py
│   │   └── weather_api.py            # Cliente OpenWeatherMap
│   ├── transform/                    # Modulo de transformacion
│   │   ├── __init__.py
│   │   └── clean_data.py             # Limpieza y transformacion
│   ├── load/                         # Modulo de carga
│   │   ├── __init__.py
│   │   └── database.py               # Operaciones PostgreSQL
│   └── visualize/                    # Modulo de visualizacion
│       ├── __init__.py
│       └── charts.py                 # Generacion de graficos
│
├── config/
│   └── settings.py                   # Configuracion centralizada
│
├── sql/
│   └── create_tables.sql             # DDL del modelo de datos
│
├── data/                             # Graficos generados (gitignore)
│
├── main.py                           # Orquestador del pipeline ETL
├── app.py                            # Dashboard Streamlit (alternativo)
├── requirements.txt                  # Dependencias del pipeline
├── .env                              # Variables de entorno (gitignore)
└── README.md                         # Esta documentacion
```

---

## Modelo de Datos

El sistema utiliza un **modelo dimensional** optimizado para analisis, siguiendo las mejores practicas de Data Warehousing.

### Diagrama Entidad-Relacion

```
┌─────────────────────────────────────────────────────────────────────┐
│                         MODELO DIMENSIONAL                          │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────┐         ┌─────────────────────────────────────┐
│    dim_cities       │         │           fact_weather              │
│   (Dimension)       │         │             (Hechos)                │
├─────────────────────┤         ├─────────────────────────────────────┤
│ city_id (PK)        │◀────────│ weather_id (PK)                     │
│ city_name           │         │ city_id (FK)                        │
│ country_code        │         │ temperature                         │
│ latitude            │         │ feels_like                          │
│ longitude           │         │ temp_min                            │
│ created_at          │         │ temp_max                            │
└─────────────────────┘         │ pressure                            │
                                │ humidity                            │
                                │ wind_speed                          │
                                │ wind_direction                      │
                                │ clouds_percentage                   │
                                │ weather_condition                   │
                                │ weather_description                 │
                                │ visibility                          │
                                │ recorded_at                         │
                                │ created_at                          │
                                └─────────────────────────────────────┘
```

### Tabla de Dimension: `dim_cities`

Almacena informacion maestra de las ciudades monitoreadas.

| Columna | Tipo | Descripcion |
|---------|------|-------------|
| `city_id` | SERIAL | Identificador unico (PK) |
| `city_name` | VARCHAR(100) | Nombre de la ciudad |
| `country_code` | VARCHAR(10) | Codigo ISO del pais |
| `latitude` | DECIMAL(10,6) | Latitud geografica |
| `longitude` | DECIMAL(10,6) | Longitud geografica |
| `created_at` | TIMESTAMP | Fecha de creacion |

### Tabla de Hechos: `fact_weather`

Almacena las mediciones meteorologicas historicas.

| Columna | Tipo | Unidad | Descripcion |
|---------|------|--------|-------------|
| `weather_id` | SERIAL | - | Identificador unico (PK) |
| `city_id` | INTEGER | - | Referencia a dim_cities (FK) |
| `temperature` | DECIMAL(5,2) | °C | Temperatura actual |
| `feels_like` | DECIMAL(5,2) | °C | Sensacion termica |
| `temp_min` | DECIMAL(5,2) | °C | Temperatura minima |
| `temp_max` | DECIMAL(5,2) | °C | Temperatura maxima |
| `pressure` | INTEGER | hPa | Presion atmosferica |
| `humidity` | INTEGER | % | Humedad relativa |
| `wind_speed` | DECIMAL(5,2) | m/s | Velocidad del viento |
| `wind_direction` | INTEGER | grados | Direccion del viento |
| `clouds_percentage` | INTEGER | % | Cobertura de nubes |
| `weather_condition` | VARCHAR(50) | - | Condicion (Clear, Rain, etc.) |
| `weather_description` | VARCHAR(200) | - | Descripcion detallada |
| `visibility` | INTEGER | metros | Visibilidad |
| `recorded_at` | TIMESTAMP | - | Momento de la medicion |
| `created_at` | TIMESTAMP | - | Momento de insercion |

### Indices

```sql
CREATE INDEX idx_weather_city ON fact_weather(city_id);
CREATE INDEX idx_weather_recorded ON fact_weather(recorded_at);
CREATE INDEX idx_weather_city_date ON fact_weather(city_id, recorded_at);
```

---

## Pipeline ETL

### Definicion

**ETL** (Extract, Transform, Load) es un patron de integracion de datos que consiste en:

- **Extract (Extraer)**: Obtener datos de una o mas fuentes
- **Transform (Transformar)**: Limpiar, validar y estructurar los datos
- **Load (Cargar)**: Persistir los datos en el destino final

### Modulo Extract (`src/extract/weather_api.py`)

Responsable de obtener datos desde OpenWeatherMap API.

#### Funciones Principales

```python
def get_current_weather(city_name: str, country_code: str) -> Optional[dict]
```
Obtiene el clima actual de una ciudad especifica.

**Parametros:**
- `city_name`: Nombre de la ciudad (ej: "Santiago")
- `country_code`: Codigo ISO del pais (ej: "CL")

**Retorna:** Diccionario con datos JSON de la API o `None` si hay error.

```python
def extract_all_cities(demo_mode: bool = False) -> list[dict]
```
Extrae datos de todas las ciudades configuradas.

**Parametros:**
- `demo_mode`: Si es `True`, genera datos simulados en lugar de llamar a la API

**Retorna:** Lista de diccionarios con datos del clima.

```python
def generate_demo_data() -> list[dict]
```
Genera datos simulados para pruebas cuando no hay API key configurada.

### Modulo Transform (`src/transform/clean_data.py`)

Responsable de limpiar y estructurar los datos.

#### Funciones Principales

```python
def transform_weather_data(raw_data: list[dict]) -> pd.DataFrame
```
Convierte datos crudos de la API a un DataFrame estructurado.

**Transformaciones aplicadas:**
- Extraccion de campos anidados (main, wind, weather, etc.)
- Conversion de timestamp Unix a datetime
- Mapeo de nombres de columnas

```python
def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame
```
Aplica limpieza y validacion al DataFrame.

**Operaciones:**
- Eliminacion de filas con ciudad nula
- Conversion de tipos de datos numericos
- Limpieza de espacios en strings

```python
def get_weather_summary(df: pd.DataFrame) -> dict
```
Genera estadisticas agregadas del clima.

**Retorna:**
```python
{
    "total_cities": 5,
    "avg_temperature": 20.5,
    "max_temperature": 25.7,
    "min_temperature": 15.0,
    "avg_humidity": 65.0,
    "hottest_city": "Lima",
    "coldest_city": "Bogota"
}
```

### Modulo Load (`src/load/database.py`)

Responsable de persistir datos en PostgreSQL.

#### Funciones Principales

```python
def get_connection() -> psycopg2.connection
```
Crea una conexion a la base de datos usando la configuracion de `settings.py`.

```python
def create_tables()
```
Ejecuta el script SQL para crear las tablas si no existen.

```python
def load_weather_data(df: pd.DataFrame) -> int
```
Carga los datos del DataFrame a PostgreSQL.

**Proceso:**
1. Itera sobre cada fila del DataFrame
2. Obtiene o crea la ciudad en `dim_cities`
3. Inserta la medicion en `fact_weather`

**Retorna:** Numero de registros insertados.

```python
def query_latest_weather() -> pd.DataFrame
```
Consulta el clima mas reciente de cada ciudad.

```python
def query_temperature_history(city_name: str, days: int = 7) -> pd.DataFrame
```
Consulta el historial de temperatura de una ciudad.

### Ejecucion del Pipeline

```bash
# Pipeline completo
python main.py

# Modo demo (sin API key)
python main.py --demo

# Sin carga a base de datos
python main.py --skip-db

# Configurar tablas de BD
python main.py --setup-db
```

---

## API REST

### Definicion

La API REST proporciona una interfaz HTTP para acceder a los datos del sistema. Implementada con **FastAPI**, un framework moderno de alto rendimiento.

### Caracteristicas

- **Asincrono**: Utiliza `async/await` para operaciones no bloqueantes
- **Validacion automatica**: Pydantic valida todos los datos de entrada/salida
- **Documentacion interactiva**: Swagger UI disponible en `/docs`
- **CORS habilitado**: Permite peticiones desde el frontend React

### Modelos Pydantic (`api/schemas.py`)

```python
class CityWeather(BaseModel):
    """Datos del clima actual de una ciudad."""
    city_name: str
    country_code: str
    temperature: float
    feels_like: Optional[float]
    humidity: int
    weather_condition: str
    weather_description: str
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
    feels_like: Optional[float]
    humidity: Optional[int]
```

### Sistema de Cache

La API implementa un cache en memoria para optimizar rendimiento:

```python
_weather_cache = {
    "data": None,        # Datos del clima
    "last_update": None  # Timestamp de ultima actualizacion
}
```

El cache se actualiza automaticamente al llamar al endpoint `/refresh`.

---

## Endpoints de la API

### GET `/api/weather/current`

Obtiene el clima actual de todas las ciudades monitoreadas.

**Respuesta:** `200 OK`
```json
[
    {
        "city_name": "Santiago",
        "country_code": "CL",
        "temperature": 25.72,
        "feels_like": 25.1,
        "humidity": 29,
        "weather_condition": "Clear",
        "weather_description": "cielo claro",
        "recorded_at": "2024-01-15T18:30:00"
    },
    ...
]
```

### GET `/api/weather/history/{city}`

Obtiene el historial de temperatura de una ciudad.

**Parametros de ruta:**
- `city`: Nombre de la ciudad

**Parametros de query:**
- `days`: Numero de dias (default: 7, max: 30)

**Ejemplo:** `GET /api/weather/history/Santiago?days=14`

**Respuesta:** `200 OK`
```json
[
    {
        "recorded_at": "2024-01-10T12:00:00",
        "temperature": 24.5,
        "feels_like": 24.0,
        "humidity": 45
    },
    ...
]
```

### GET `/api/weather/summary`

Obtiene estadisticas globales del clima.

**Respuesta:** `200 OK`
```json
{
    "total_cities": 5,
    "avg_temperature": 20.5,
    "max_temperature": 25.72,
    "min_temperature": 15.05,
    "avg_humidity": 52.6,
    "hottest_city": "Santiago",
    "coldest_city": "Bogota"
}
```

### GET `/api/cities`

Obtiene la lista de ciudades monitoreadas.

**Respuesta:** `200 OK`
```json
[
    {"name": "Santiago", "country": "CL"},
    {"name": "Buenos Aires", "country": "AR"},
    {"name": "Lima", "country": "PE"},
    {"name": "Bogota", "country": "CO"},
    {"name": "Mexico City", "country": "MX"}
]
```

### POST `/api/weather/refresh`

Ejecuta el pipeline ETL y actualiza los datos.

**Respuesta:** `200 OK`
```json
{
    "success": true,
    "message": "Datos actualizados correctamente",
    "cities_updated": 5
}
```

### GET `/api/health`

Endpoint de health check para monitoreo.

**Respuesta:** `200 OK`
```json
{
    "status": "healthy",
    "timestamp": "2024-01-15T18:30:00.000000",
    "cache_available": true,
    "last_update": "2024-01-15T18:25:00.000000"
}
```

---

## Frontend React

### Definicion

El frontend es una **Single Page Application (SPA)** construida con React 18, que consume la API REST y presenta los datos en un dashboard interactivo con tema dark mode.

### Configuracion de Vite

```javascript
// vite.config.js
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
```

El proxy redirige todas las peticiones `/api/*` al backend FastAPI.

### Sistema de Estilos (Dark Mode)

Variables CSS personalizadas en `index.css`:

```css
:root {
  --bg-primary: #0f172a;     /* Fondo principal */
  --bg-secondary: #1e293b;   /* Fondo secundario */
  --bg-card: #334155;        /* Fondo de tarjetas */
  --text-primary: #f1f5f9;   /* Texto principal */
  --text-secondary: #94a3b8; /* Texto secundario */
  --accent: #3b82f6;         /* Color de acento (azul) */
  --accent-warm: #f59e0b;    /* Acento calido (naranja) */
  --accent-cold: #06b6d4;    /* Acento frio (cyan) */
  --accent-hot: #ef4444;     /* Acento caliente (rojo) */
}
```

### Cliente API (`services/api.js`)

```javascript
const API_BASE_URL = '/api';

export async function fetchCurrentWeather() {
  const response = await fetch(`${API_BASE_URL}/weather/current`);
  if (!response.ok) throw new Error('Error al obtener datos');
  return response.json();
}

export async function fetchWeatherSummary() { ... }
export async function fetchWeatherHistory(city, days) { ... }
export async function fetchCities() { ... }
export async function refreshWeather() { ... }
```

---

## Componentes del Frontend

### App.jsx

Componente raiz que orquesta la aplicacion.

**Estado:**
- `weatherData`: Array con datos del clima por ciudad
- `summary`: Objeto con estadisticas globales
- `lastUpdate`: Timestamp de ultima actualizacion
- `isLoading`: Estado de carga inicial
- `isRefreshing`: Estado de actualizacion manual
- `error`: Mensaje de error si existe

**Flujo:**
1. Al montar, ejecuta `loadData()` para obtener datos iniciales
2. Renderiza `Header`, `StatsPanel`, tarjetas `WeatherCard` y `TemperatureChart`
3. El boton de refresh ejecuta `handleRefresh()` que llama a la API

### Header.jsx

Encabezado con titulo, ultima actualizacion y boton de refresh.

**Props:**
- `lastUpdate`: Fecha de ultima actualizacion
- `onRefresh`: Callback para actualizar datos
- `isLoading`: Estado de carga (anima el icono)

### WeatherCard.jsx

Tarjeta individual con informacion del clima de una ciudad.

**Props:**
- `data`: Objeto con datos del clima

**Caracteristicas:**
- Icono dinamico segun condicion climatica (Sol, Nubes, Lluvia, etc.)
- Color de temperatura dinamico segun valor (rojo > 30°, azul < 10°)
- Muestra: temperatura, sensacion termica, humedad, viento

### StatsPanel.jsx

Panel con KPIs globales.

**Props:**
- `summary`: Objeto con estadisticas agregadas

**Metricas mostradas:**
- Temperatura promedio
- Temperatura maxima (y ciudad)
- Temperatura minima (y ciudad)
- Humedad promedio
- Total de ciudades

### TemperatureChart.jsx

Grafico de barras comparativo de temperaturas.

**Props:**
- `weatherData`: Array con datos del clima

**Caracteristicas:**
- Usa Recharts para renderizado
- Barras coloreadas segun temperatura
- Tooltip personalizado con dark mode
- Ordenado de mayor a menor temperatura

---

## Instalacion y Configuracion

### Prerrequisitos

- Python 3.11 o superior
- Node.js 18 o superior
- PostgreSQL 14 o superior (opcional)
- Cuenta en OpenWeatherMap (para API key)

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd proyecto-data-engineer
```

### 2. Configurar Variables de Entorno

Crear archivo `.env` en la raiz:

```env
# API de OpenWeatherMap
OPENWEATHER_API_KEY=tu_api_key_aqui

# Base de datos PostgreSQL (opcional)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=weather_db
DB_USER=tu_usuario
DB_PASSWORD=tu_password
```

### 3. Instalar Dependencias del Pipeline

```bash
# Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o: venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### 4. Instalar Dependencias de la API

```bash
pip install -r api/requirements.txt
```

### 5. Instalar Dependencias del Frontend

```bash
cd frontend
npm install
cd ..
```

### 6. Configurar Base de Datos (Opcional)

```bash
# Crear base de datos en PostgreSQL
createdb weather_db

# Crear tablas
python main.py --setup-db
```

---

## Uso del Sistema

### Ejecutar Pipeline ETL

```bash
# Con API real
python main.py

# Modo demo (datos simulados)
python main.py --demo

# Sin base de datos
python main.py --skip-db
```

### Ejecutar API + Frontend

**Terminal 1 - Backend:**
```bash
cd proyecto-data-engineer
uvicorn api.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd proyecto-data-engineer/frontend
npm run dev
```

**Acceder:**
- Frontend: http://localhost:5173
- API Docs: http://localhost:8000/docs

### Ejecutar Dashboard Streamlit (Alternativo)

```bash
streamlit run app.py
```

Acceder: http://localhost:8501

---

## Recursos Adicionales

### OpenWeatherMap API

- Documentacion: https://openweathermap.org/api
- Obtener API Key: https://openweathermap.org/appid

### Tecnologias Utilizadas

- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Vite: https://vitejs.dev/
- Recharts: https://recharts.org/
- Pandas: https://pandas.pydata.org/
- PostgreSQL: https://www.postgresql.org/

---

## Licencia

Este proyecto es de uso educativo y demostrativo.

---

*Documentacion generada para el proyecto Weather Data Pipeline & Dashboard*
