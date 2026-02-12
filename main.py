"""
Pipeline ETL de Datos Meteorológicos
=====================================
Este script ejecuta el pipeline completo:
1. Extrae datos de la API de OpenWeatherMap
2. Transforma y limpia los datos
3. Carga a PostgreSQL
4. Genera visualizaciones
"""

from src.extract.weather_api import extract_all_cities
from src.transform.clean_data import transform_weather_data, get_weather_summary
from src.load.database import create_tables, load_weather_data, query_latest_weather
from src.visualize.charts import create_weather_dashboard


def run_etl_pipeline(skip_db: bool = False, demo_mode: bool = False):
    """
    Ejecuta el pipeline ETL completo.

    Args:
        skip_db: Si es True, no carga datos a la base de datos
        demo_mode: Si es True, usa datos simulados
    """
    print("=" * 50)
    print("PIPELINE ETL - DATOS METEOROLÓGICOS")
    if demo_mode:
        print("(MODO DEMO)")
    print("=" * 50)

    # 1. EXTRACT
    print("\n[1/4] EXTRACCIÓN")
    print("-" * 30)
    raw_data = extract_all_cities(demo_mode=demo_mode)

    if not raw_data:
        print("Error: No se pudieron extraer datos. Verifica tu API key.")
        return

    # 2. TRANSFORM
    print("\n[2/4] TRANSFORMACIÓN")
    print("-" * 30)
    df = transform_weather_data(raw_data)
    print(f"Registros transformados: {len(df)}")

    # Mostrar resumen
    summary = get_weather_summary(df)
    print(f"\nResumen:")
    print(f"  - Temperatura promedio: {summary['avg_temperature']}°C")
    print(f"  - Ciudad más caliente: {summary['hottest_city']}")
    print(f"  - Ciudad más fría: {summary['coldest_city']}")

    # 3. LOAD
    print("\n[3/4] CARGA")
    print("-" * 30)
    if skip_db:
        print("Carga a BD omitida (modo skip_db)")
    else:
        try:
            load_weather_data(df)
        except Exception as e:
            print(f"Error al cargar a BD: {e}")
            print("Continuando sin carga a BD...")

    # 4. VISUALIZE
    print("\n[4/4] VISUALIZACIÓN")
    print("-" * 30)
    create_weather_dashboard(df)

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETADO")
    print("=" * 50)

    return df


def setup_database():
    """Configura la base de datos (crear tablas)."""
    print("Configurando base de datos...")
    create_tables()
    print("Base de datos configurada")


if __name__ == "__main__":
    import sys

    args = sys.argv[1:]

    if "--setup-db" in args:
        setup_database()
    else:
        skip_db = "--skip-db" in args or "--demo" in args
        demo_mode = "--demo" in args
        run_etl_pipeline(skip_db=skip_db, demo_mode=demo_mode)
