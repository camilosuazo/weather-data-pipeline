# Guía Completa del Proyecto: Pipeline ETL de Datos Meteorológicos

## Tabla de Contenidos
1. [¿Qué es este proyecto?](#1-qué-es-este-proyecto)
2. [Conceptos básicos que debes conocer](#2-conceptos-básicos-que-debes-conocer)
3. [Estructura del proyecto](#3-estructura-del-proyecto)
4. [Explicación de cada archivo](#4-explicación-de-cada-archivo)
5. [¿Cómo funciona el pipeline?](#5-cómo-funciona-el-pipeline)
6. [Variables de entorno explicadas](#6-variables-de-entorno-explicadas)
7. [Base de datos y SQL](#7-base-de-datos-y-sql)
8. [Cómo ejecutar el proyecto](#8-cómo-ejecutar-el-proyecto)
9. [Glosario de términos](#9-glosario-de-términos)

---

## 1. ¿Qué es este proyecto?

Este es un **pipeline ETL** (Extracción, Transformación y Carga) que:

1. **Extrae** datos del clima de diferentes ciudades usando una API
2. **Transforma** esos datos crudos en información limpia y estructurada
3. **Carga** la información en una base de datos PostgreSQL
4. **Visualiza** los resultados con gráficos

### ¿Para qué sirve?

Imagina que trabajas en una empresa que necesita monitorear el clima de varias ciudades latinoamericanas. Este proyecto automatiza todo el proceso de:
- Obtener los datos de internet
- Limpiarlos y organizarlos
- Guardarlos para análisis histórico
- Crear reportes visuales

Este tipo de proyectos es muy común en el mundo real del Data Engineering.

---

## 2. Conceptos básicos que debes conocer

### ¿Qué es ETL?

**ETL** significa:
- **E**xtract (Extraer): Obtener datos de alguna fuente (API, archivo, base de datos)
- **T**ransform (Transformar): Limpiar, validar y dar formato a los datos
- **L**oad (Cargar): Guardar los datos procesados en un destino (base de datos, archivo)

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   EXTRACT   │ --> │  TRANSFORM  │ --> │    LOAD     │
│             │     │             │     │             │
│ Obtener     │     │ Limpiar     │     │ Guardar     │
│ datos       │     │ datos       │     │ datos       │
└─────────────┘     └─────────────┘     └─────────────┘
```

### ¿Qué es una API?

Una **API** (Application Programming Interface) es como un "mesero" entre tu programa y un servicio externo.

**Ejemplo real:**
1. Tú (tu programa) quieres saber el clima de Santiago
2. Le pides al "mesero" (API de OpenWeatherMap): "Dame el clima de Santiago"
3. El mesero va a la cocina (servidores de OpenWeatherMap)
4. Te trae la respuesta: "Santiago: 18°C, humedad 65%, cielo despejado"

```python
# Así se ve una petición a una API en código:
respuesta = requests.get("https://api.openweathermap.org/data/2.5/weather?q=Santiago")
```

### ¿Qué es un entorno virtual (venv)?

Un **entorno virtual** es una carpeta aislada donde instalas las librerías específicas de tu proyecto.

**¿Por qué es necesario?**

Imagina que tienes dos proyectos:
- Proyecto A necesita pandas versión 1.0
- Proyecto B necesita pandas versión 2.0

Si instalas todo globalmente, tendrás conflictos. Con entornos virtuales, cada proyecto tiene sus propias librerías.

```
Tu computadora
│
├── proyecto-clima/
│   └── venv/           <-- Entorno virtual con pandas 2.1
│       └── pandas 2.1
│
└── proyecto-ventas/
    └── venv/           <-- Entorno virtual con pandas 1.5
        └── pandas 1.5
```

### ¿Qué es pandas?

**pandas** es la librería más popular de Python para manipular datos. Piensa en ella como "Excel en Python".

```python
# Con pandas puedes hacer cosas como:
import pandas as pd

# Crear una tabla de datos
datos = pd.DataFrame({
    "ciudad": ["Santiago", "Lima", "Bogotá"],
    "temperatura": [18, 22, 14]
})

# Calcular el promedio
promedio = datos["temperatura"].mean()  # Resultado: 18
```

### ¿Qué es PostgreSQL?

**PostgreSQL** es un sistema de base de datos. Piensa en él como un "Excel muy poderoso" que:
- Puede manejar millones de filas
- Permite consultas complejas
- Guarda los datos de forma permanente
- Múltiples usuarios pueden acceder al mismo tiempo

---

## 3. Estructura del proyecto

```
proyecto-data-engineer/
│
├── .env                    # Variables secretas (API keys, contraseñas)
├── .env.example            # Ejemplo de qué variables necesitas
├── .gitignore              # Archivos que Git debe ignorar
├── requirements.txt        # Lista de librerías necesarias
├── main.py                 # Script principal que ejecuta todo
│
├── config/
│   └── settings.py         # Configuración centralizada
│
├── src/                    # Código fuente (source)
│   ├── extract/
│   │   └── weather_api.py  # Código para obtener datos de la API
│   │
│   ├── transform/
│   │   └── clean_data.py   # Código para limpiar datos
│   │
│   ├── load/
│   │   └── database.py     # Código para guardar en PostgreSQL
│   │
│   └── visualize/
│       └── charts.py       # Código para crear gráficos
│
├── sql/
│   └── create_tables.sql   # Comandos para crear tablas en la BD
│
├── data/                   # Carpeta para archivos generados
│   ├── temperaturas_actuales.png
│   └── humedad_comparativa.png
│
└── venv/                   # Entorno virtual (no se sube a Git)
```

---

## 4. Explicación de cada archivo

### 4.1 `main.py` - El director de orquesta

Este archivo coordina todo el proceso. Es como el "director de orquesta" que dice:
1. Primero, extrae los datos
2. Luego, transfórmalos
3. Después, cárgalos a la base de datos
4. Finalmente, crea los gráficos

```python
# Versión simplificada de main.py:

def run_etl_pipeline():
    # Paso 1: EXTRAER datos de la API
    raw_data = extract_all_cities()

    # Paso 2: TRANSFORMAR los datos
    df = transform_weather_data(raw_data)

    # Paso 3: CARGAR a la base de datos
    load_weather_data(df)

    # Paso 4: VISUALIZAR
    create_weather_dashboard(df)
```

**Modos de ejecución:**
- `python main.py` → Ejecuta todo el pipeline
- `python main.py --skip-db` → Sin base de datos
- `python main.py --demo` → Con datos simulados (para pruebas)
- `python main.py --setup-db` → Solo crea las tablas

---

### 4.2 `config/settings.py` - La configuración

Este archivo centraliza toda la configuración del proyecto.

```python
# ¿Qué hace cada parte?

# 1. Importar librerías necesarias
import os                      # Para acceder a variables del sistema
from dotenv import load_dotenv # Para leer el archivo .env

# 2. Cargar las variables de entorno
load_dotenv()  # Esto lee el archivo .env y carga las variables

# 3. Configuración de la API
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
# os.getenv() busca una variable de entorno llamada "OPENWEATHER_API_KEY"
# Si existe, retorna su valor. Si no, retorna None.

OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5"
# Esta es la dirección base de la API de OpenWeatherMap

# 4. Configuración de la base de datos
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),  # "localhost" es el valor por defecto
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "weather_db"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

# 5. Lista de ciudades a monitorear
CITIES = [
    {"name": "Santiago", "country": "CL"},
    {"name": "Buenos Aires", "country": "AR"},
    # ... más ciudades
]
```

---

### 4.3 `src/extract/weather_api.py` - Obtener datos

Este archivo se conecta a la API de OpenWeatherMap y descarga los datos del clima.

```python
# Explicación paso a paso:

import requests  # Librería para hacer peticiones HTTP (como un navegador)

def get_current_weather(city_name: str, country_code: str):
    """
    Obtiene el clima de una ciudad.

    Parámetros:
    - city_name: Nombre de la ciudad (ej: "Santiago")
    - country_code: Código del país (ej: "CL" para Chile)
    """

    # 1. Construir la URL de la API
    url = f"{OPENWEATHER_BASE_URL}/weather"

    # 2. Definir los parámetros de la petición
    params = {
        "q": f"{city_name},{country_code}",  # Ciudad y país
        "appid": OPENWEATHER_API_KEY,         # Tu clave de API
        "units": "metric",                    # Celsius en lugar de Kelvin
        "lang": "es"                          # Respuestas en español
    }

    # 3. Hacer la petición a la API
    response = requests.get(url, params=params, timeout=10)

    # 4. Verificar si hubo error
    response.raise_for_status()  # Lanza error si el código no es 200

    # 5. Retornar los datos en formato diccionario
    return response.json()
```

**¿Qué datos retorna la API?**

```json
{
    "name": "Santiago",
    "main": {
        "temp": 18.5,
        "feels_like": 17.2,
        "humidity": 65,
        "pressure": 1015
    },
    "weather": [
        {"main": "Clear", "description": "cielo despejado"}
    ],
    "wind": {
        "speed": 3.5,
        "deg": 180
    }
}
```

---

### 4.4 `src/transform/clean_data.py` - Limpiar datos

Este archivo toma los datos "crudos" de la API y los convierte en una tabla limpia.

```python
import pandas as pd

def transform_weather_data(raw_data: list) -> pd.DataFrame:
    """
    Transforma datos crudos de la API a un DataFrame limpio.

    ¿Qué es un DataFrame?
    Es como una tabla de Excel en Python. Tiene filas y columnas.
    """

    transformed = []  # Lista para guardar datos transformados

    # Procesar cada ciudad
    for data in raw_data:
        # Extraer los datos que necesitamos
        record = {
            "city_name": data.get("name"),
            "temperature": data.get("main", {}).get("temp"),
            "humidity": data.get("main", {}).get("humidity"),
            # ... más campos
        }
        transformed.append(record)

    # Convertir la lista a DataFrame
    df = pd.DataFrame(transformed)

    return df

# ¿Qué hace data.get("main", {}).get("temp")?
#
# Es una forma segura de acceder a datos anidados:
# - data.get("main", {}) → Busca "main" en data, si no existe retorna {}
# - .get("temp") → Busca "temp" en el resultado anterior
#
# Si usaras data["main"]["temp"] y "main" no existe, Python daría error.
# Con .get() simplemente retorna None si no encuentra el dato.
```

**Antes y después de la transformación:**

```
ANTES (datos crudos de la API):
{
    "name": "Santiago",
    "main": {"temp": 18.5, "humidity": 65},
    "weather": [{"description": "cielo despejado"}]
}

DESPUÉS (DataFrame limpio):
| city_name | temperature | humidity | weather_description |
|-----------|-------------|----------|---------------------|
| Santiago  | 18.5        | 65       | cielo despejado     |
```

---

### 4.5 `src/load/database.py` - Guardar datos

Este archivo guarda los datos en PostgreSQL.

```python
import psycopg2  # Librería para conectarse a PostgreSQL

def get_connection():
    """Crea una conexión a la base de datos."""
    return psycopg2.connect(**DB_CONFIG)
    # **DB_CONFIG desempaqueta el diccionario:
    # Es equivalente a: psycopg2.connect(host="localhost", port="5432", ...)

def load_weather_data(df: pd.DataFrame):
    """
    Guarda los datos del DataFrame en la base de datos.
    """

    # 1. Conectar a la base de datos
    conn = get_connection()

    # 2. Crear un cursor (como un "puntero" para ejecutar comandos)
    cursor = conn.cursor()

    # 3. Por cada fila del DataFrame, insertar en la tabla
    for _, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO fact_weather (city_id, temperature, humidity, ...)
            VALUES (%s, %s, %s, ...)
            """,
            (row["city_id"], row["temperature"], row["humidity"], ...)
        )

    # 4. Confirmar los cambios (commit)
    conn.commit()

    # 5. Cerrar la conexión
    conn.close()
```

**Conceptos importantes:**

- **Conexión (connection)**: Es como "abrir la puerta" a la base de datos
- **Cursor**: Es el "mensajero" que ejecuta tus comandos SQL
- **Commit**: Confirma que los cambios son permanentes
- **Close**: Cierra la conexión (siempre debes cerrarla)

---

### 4.6 `src/visualize/charts.py` - Crear gráficos

Este archivo genera visualizaciones usando matplotlib.

```python
import matplotlib.pyplot as plt  # Librería para gráficos

def plot_current_temperatures(df: pd.DataFrame, save_path: str = None):
    """
    Crea un gráfico de barras con las temperaturas.
    """

    # 1. Crear la figura (el "lienzo")
    fig, ax = plt.subplots()

    # 2. Crear el gráfico de barras
    ax.bar(df["city_name"], df["temperature"])

    # 3. Agregar etiquetas
    ax.set_xlabel("Ciudad")
    ax.set_ylabel("Temperatura (°C)")
    ax.set_title("Temperatura Actual por Ciudad")

    # 4. Guardar el gráfico como imagen
    if save_path:
        plt.savefig(save_path)

    # 5. Mostrar el gráfico
    plt.show()
```

---

### 4.7 `sql/create_tables.sql` - Estructura de la base de datos

Este archivo define cómo se organizan los datos en PostgreSQL.

```sql
-- TABLA DE CIUDADES (dimensión)
-- Guarda información que no cambia frecuentemente

CREATE TABLE dim_cities (
    city_id SERIAL PRIMARY KEY,    -- ID único, se genera automáticamente
    city_name VARCHAR(100),        -- Nombre de la ciudad (texto hasta 100 caracteres)
    country_code VARCHAR(10),      -- Código del país
    latitude DECIMAL(10, 6),       -- Latitud con 6 decimales
    longitude DECIMAL(10, 6)       -- Longitud con 6 decimales
);

-- TABLA DE MEDICIONES (hechos)
-- Guarda las mediciones que cambian constantemente

CREATE TABLE fact_weather (
    weather_id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES dim_cities(city_id),  -- Referencia a la tabla de ciudades
    temperature DECIMAL(5, 2),     -- Ej: 999.99
    humidity INTEGER,              -- Número entero
    recorded_at TIMESTAMP          -- Fecha y hora de la medición
);
```

**¿Por qué dos tablas?**

Este diseño se llama **modelo dimensional** (star schema):

```
                    ┌─────────────────┐
                    │   dim_cities    │
                    │ (información    │
                    │  de ciudades)   │
                    └────────┬────────┘
                             │
                             │ city_id
                             │
                    ┌────────▼────────┐
                    │  fact_weather   │
                    │ (mediciones     │
                    │  del clima)     │
                    └─────────────────┘
```

**Ventajas:**
- No repetimos información (el nombre de la ciudad se guarda una sola vez)
- Consultas más rápidas
- Fácil de entender y mantener

---

### 4.8 `requirements.txt` - Dependencias

Lista todas las librerías que necesita el proyecto.

```
requests==2.31.0        # Para hacer peticiones HTTP a APIs
pandas==2.1.4           # Para manipular datos (como Excel)
psycopg2-binary==2.9.9  # Para conectar con PostgreSQL
python-dotenv==1.0.0    # Para leer archivos .env
matplotlib==3.8.2       # Para crear gráficos
plotly==5.18.0          # Para gráficos interactivos (opcional)
```

**¿Por qué especificar versiones?**

```
requests==2.31.0   # Versión exacta (recomendado para producción)
requests>=2.31.0   # Esta versión o superior
requests~=2.31.0   # Compatible con 2.31.x
```

Especificar versiones evita que tu código deje de funcionar cuando una librería se actualiza.

---

### 4.9 `.gitignore` - Archivos ignorados

Le dice a Git qué archivos NO debe subir al repositorio.

```
# Nunca subir archivos con secretos
.env                 # Contiene tu API key y contraseñas

# Nunca subir el entorno virtual (es muy grande y cada uno lo genera)
venv/

# Archivos generados por Python
__pycache__/
*.pyc

# Archivos del sistema operativo
.DS_Store            # macOS
Thumbs.db            # Windows
```

**¿Por qué ignorar estos archivos?**

- `.env`: Contiene secretos que no deben ser públicos
- `venv/`: Cada desarrollador crea el suyo con `pip install`
- `__pycache__/`: Python los regenera automáticamente

---

## 5. ¿Cómo funciona el pipeline?

### Flujo completo paso a paso

```
┌──────────────────────────────────────────────────────────────────────┐
│                           PIPELINE ETL                                │
└──────────────────────────────────────────────────────────────────────┘

     ┌─────────────┐
     │   main.py   │  ← Punto de entrada
     └──────┬──────┘
            │
            ▼
┌───────────────────────────────────────────────────────────────────────┐
│ PASO 1: EXTRACCIÓN                                                    │
│                                                                       │
│  ┌──────────────┐         ┌─────────────────┐         ┌────────────┐ │
│  │ weather_     │ ──────► │  OpenWeatherMap │ ──────► │ Datos JSON │ │
│  │ api.py       │ Petición│      API        │Respuesta│   crudos   │ │
│  └──────────────┘         └─────────────────┘         └────────────┘ │
│                                                                       │
│  Para cada ciudad: Santiago, Buenos Aires, Lima, Bogotá, México      │
└───────────────────────────────────────────────────────────────────────┘
            │
            │ Lista de diccionarios con datos crudos
            ▼
┌───────────────────────────────────────────────────────────────────────┐
│ PASO 2: TRANSFORMACIÓN                                                │
│                                                                       │
│  ┌──────────────┐                              ┌────────────────────┐ │
│  │ clean_       │                              │    DataFrame       │ │
│  │ data.py      │ ────────────────────────────►│    (tabla limpia)  │ │
│  └──────────────┘                              └────────────────────┘ │
│                                                                       │
│  - Extraer campos relevantes                                         │
│  - Convertir tipos de datos                                          │
│  - Manejar valores nulos                                             │
│  - Calcular métricas                                                 │
└───────────────────────────────────────────────────────────────────────┘
            │
            │ DataFrame de pandas
            ▼
┌───────────────────────────────────────────────────────────────────────┐
│ PASO 3: CARGA                                                         │
│                                                                       │
│  ┌──────────────┐         ┌─────────────────┐                        │
│  │ database.py  │ ──────► │   PostgreSQL    │                        │
│  └──────────────┘ INSERT  │   dim_cities    │                        │
│                           │   fact_weather  │                        │
│                           └─────────────────┘                        │
└───────────────────────────────────────────────────────────────────────┘
            │
            │ DataFrame (también se usa para visualización)
            ▼
┌───────────────────────────────────────────────────────────────────────┐
│ PASO 4: VISUALIZACIÓN                                                 │
│                                                                       │
│  ┌──────────────┐         ┌─────────────────┐                        │
│  │ charts.py    │ ──────► │   Gráficos PNG  │                        │
│  └──────────────┘         │   - Temperaturas│                        │
│                           │   - Humedad     │                        │
│                           └─────────────────┘                        │
└───────────────────────────────────────────────────────────────────────┘
```

---

## 6. Variables de entorno explicadas

### ¿Qué son las variables de entorno?

Son valores de configuración que viven FUERA de tu código. Piensa en ellas como "secretos" que tu programa necesita pero que no deben estar escritos directamente en el código.

### ¿Por qué usarlas?

**Problema sin variables de entorno:**

```python
# MAL: El secreto está expuesto en el código
API_KEY = "mi_clave_secreta_123"
PASSWORD = "mi_password_super_seguro"
```

Si subes este código a GitHub, cualquiera puede ver tus credenciales.

**Solución con variables de entorno:**

```python
# BIEN: Los secretos vienen del ambiente
API_KEY = os.getenv("API_KEY")
PASSWORD = os.getenv("PASSWORD")
```

Los valores reales están en el archivo `.env` que NUNCA se sube a GitHub.

### Archivo `.env` de este proyecto

```bash
# Este archivo contiene tus secretos
# NUNCA lo subas a GitHub (está en .gitignore)

# Tu clave de API de OpenWeatherMap
OPENWEATHER_API_KEY=6110f33e50d643a94ba425536d673bee

# Configuración de PostgreSQL
DB_HOST=localhost      # Dónde está la base de datos (localhost = tu computadora)
DB_PORT=5432           # Puerto de PostgreSQL (5432 es el estándar)
DB_NAME=weather_db     # Nombre de tu base de datos
DB_USER=tu_usuario     # Usuario de PostgreSQL
DB_PASSWORD=tu_clave   # Contraseña de PostgreSQL
```

### ¿Cómo funcionan?

```
┌─────────────────┐
│    .env         │   Archivo con secretos
│                 │
│ API_KEY=abc123  │
└────────┬────────┘
         │
         │  load_dotenv() lee el archivo
         ▼
┌─────────────────┐
│   Sistema       │   Variables cargadas en memoria
│   Operativo     │
│                 │
│ API_KEY=abc123  │
└────────┬────────┘
         │
         │  os.getenv("API_KEY")
         ▼
┌─────────────────┐
│   Tu código     │   Usa los valores
│                 │
│ key = "abc123"  │
└─────────────────┘
```

---

## 7. Base de datos y SQL

### ¿Por qué usar una base de datos?

Sin base de datos, tus datos se pierden cuando el programa termina.

```
Sin BD:                          Con BD:
┌──────────┐                     ┌──────────┐
│ Programa │                     │ Programa │
│   ↓      │                     │   ↓      │
│  Datos   │                     │  Datos   │
│   ↓      │                     │   ↓      │
│ (se      │                     │PostgreSQL│
│ pierden) │                     │   ↓      │
└──────────┘                     │ Guardado │
                                 │ siempre  │
                                 └──────────┘
```

### SQL básico

**SQL** (Structured Query Language) es el lenguaje para hablar con bases de datos.

```sql
-- CREAR una tabla
CREATE TABLE ciudades (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100)
);

-- INSERTAR datos
INSERT INTO ciudades (nombre) VALUES ('Santiago');

-- CONSULTAR datos
SELECT * FROM ciudades;                    -- Todos los datos
SELECT nombre FROM ciudades;               -- Solo nombres
SELECT * FROM ciudades WHERE id = 1;       -- Filtrar por condición

-- ACTUALIZAR datos
UPDATE ciudades SET nombre = 'Santiago de Chile' WHERE id = 1;

-- ELIMINAR datos
DELETE FROM ciudades WHERE id = 1;
```

### Modelo de datos de este proyecto

```
┌─────────────────────────────────────┐
│            dim_cities               │
├─────────────────────────────────────┤
│ city_id (PK)    │ 1                 │
│ city_name       │ "Santiago"        │
│ country_code    │ "CL"              │
│ latitude        │ -33.4489          │
│ longitude       │ -70.6693          │
└─────────────────────────────────────┘
           │
           │ city_id (FK)
           ▼
┌─────────────────────────────────────┐
│           fact_weather              │
├─────────────────────────────────────┤
│ weather_id (PK) │ 1                 │
│ city_id (FK)    │ 1                 │  ← Referencia a dim_cities
│ temperature     │ 18.5              │
│ humidity        │ 65                │
│ recorded_at     │ 2024-01-15 10:00  │
└─────────────────────────────────────┘

PK = Primary Key (identificador único)
FK = Foreign Key (referencia a otra tabla)
```

---

## 8. Cómo ejecutar el proyecto

### Paso 1: Preparar el entorno

```bash
# 1. Abrir terminal y navegar al proyecto
cd ~/Documents/Proyectos/proyecto-data-engineer

# 2. Crear entorno virtual (solo la primera vez)
python3 -m venv venv

# 3. Activar el entorno virtual
source venv/bin/activate    # En Mac/Linux
# venv\Scripts\activate     # En Windows

# 4. Instalar dependencias (solo la primera vez)
pip install -r requirements.txt
```

### Paso 2: Configurar variables de entorno

```bash
# 1. Copiar el archivo de ejemplo
cp .env.example .env

# 2. Editar .env con tus credenciales
# Usa cualquier editor de texto
```

### Paso 3: Ejecutar el pipeline

```bash
# Opción 1: Modo demo (datos simulados)
python main.py --demo

# Opción 2: Datos reales sin base de datos
python main.py --skip-db

# Opción 3: Pipeline completo con base de datos
python main.py --setup-db    # Crear tablas (primera vez)
python main.py               # Ejecutar pipeline
```

### Verificar resultados

```bash
# Ver los gráficos generados
ls data/
# temperaturas_actuales.png
# humedad_comparativa.png

# Abrir un gráfico (Mac)
open data/temperaturas_actuales.png
```

---

## 9. Glosario de términos

| Término | Significado |
|---------|-------------|
| **API** | Interfaz para comunicarse con servicios externos |
| **API Key** | Clave única que te identifica ante una API |
| **Commit** | Confirmar cambios en una base de datos |
| **CSV** | Formato de archivo con datos separados por comas |
| **Cursor** | Objeto para ejecutar comandos SQL |
| **DataFrame** | Tabla de datos en pandas |
| **ETL** | Extract, Transform, Load - proceso de datos |
| **Foreign Key** | Columna que referencia a otra tabla |
| **Git** | Sistema de control de versiones |
| **HTTP** | Protocolo de comunicación web |
| **JSON** | Formato de datos (JavaScript Object Notation) |
| **Librería** | Código reutilizable que puedes importar |
| **Módulo** | Archivo Python que puedes importar |
| **ORM** | Object-Relational Mapping - abstracción de BD |
| **Pandas** | Librería Python para análisis de datos |
| **Pipeline** | Secuencia de pasos automatizados |
| **PostgreSQL** | Sistema de gestión de base de datos |
| **Primary Key** | Identificador único de cada fila |
| **Query** | Consulta a una base de datos |
| **Request** | Petición HTTP a un servidor |
| **Response** | Respuesta del servidor a una petición |
| **Schema** | Estructura/diseño de una base de datos |
| **SQL** | Lenguaje para bases de datos relacionales |
| **Timestamp** | Fecha y hora en formato estándar |
| **URL** | Dirección web |
| **Variable de entorno** | Configuración externa al código |
| **venv** | Entorno virtual de Python |

---

## Próximos pasos sugeridos

Una vez que domines este proyecto, puedes:

1. **Agregar más ciudades** - Editar `config/settings.py`
2. **Automatizar la ejecución** - Usar cron (Linux/Mac) o Task Scheduler (Windows)
3. **Agregar más fuentes de datos** - Otras APIs de clima, datos de terremotos, etc.
4. **Mejorar las visualizaciones** - Usar Plotly para gráficos interactivos
5. **Crear una API propia** - Exponer tus datos con FastAPI o Flask
6. **Implementar Airflow** - Para orquestar pipelines más complejos

---

**¡Felicitaciones!** Si llegaste hasta aquí, tienes una base sólida para entender proyectos de Data Engineering.

La clave es practicar: modifica el código, rompe cosas, arregla errores. Así se aprende.
