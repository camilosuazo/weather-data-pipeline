import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def setup_style():
    """Configura el estilo de los gráficos."""
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams["figure.figsize"] = (12, 6)
    plt.rcParams["font.size"] = 10


def plot_current_temperatures(df: pd.DataFrame, save_path: str = None):
    """
    Gráfico de barras con temperaturas actuales por ciudad.

    Args:
        df: DataFrame con columnas city_name y temperature
        save_path: Ruta para guardar la imagen (opcional)
    """
    setup_style()

    fig, ax = plt.subplots()

    colors = plt.cm.RdYlBu_r(
        (df["temperature"] - df["temperature"].min()) /
        (df["temperature"].max() - df["temperature"].min())
    )

    bars = ax.bar(df["city_name"], df["temperature"], color=colors)

    ax.set_xlabel("Ciudad")
    ax.set_ylabel("Temperatura (°C)")
    ax.set_title("Temperatura Actual por Ciudad")

    # Agregar valores sobre las barras
    for bar, temp in zip(bars, df["temperature"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{temp:.1f}°",
            ha="center",
            va="bottom",
            fontsize=9
        )

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Gráfico guardado en: {save_path}")

    plt.show()


def plot_temperature_history(df: pd.DataFrame, city_name: str, save_path: str = None):
    """
    Gráfico de línea con historial de temperatura.

    Args:
        df: DataFrame con columnas recorded_at, temperature, feels_like
        city_name: Nombre de la ciudad para el título
        save_path: Ruta para guardar la imagen (opcional)
    """
    setup_style()

    fig, ax = plt.subplots()

    ax.plot(df["recorded_at"], df["temperature"],
            marker="o", label="Temperatura", linewidth=2)
    ax.plot(df["recorded_at"], df["feels_like"],
            marker="s", label="Sensación térmica", linewidth=2, alpha=0.7)

    ax.set_xlabel("Fecha")
    ax.set_ylabel("Temperatura (°C)")
    ax.set_title(f"Historial de Temperatura - {city_name}")
    ax.legend()

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Gráfico guardado en: {save_path}")

    plt.show()


def plot_humidity_comparison(df: pd.DataFrame, save_path: str = None):
    """
    Gráfico de barras horizontales con humedad por ciudad.

    Args:
        df: DataFrame con columnas city_name y humidity
        save_path: Ruta para guardar la imagen (opcional)
    """
    setup_style()

    fig, ax = plt.subplots()

    colors = plt.cm.Blues(df["humidity"] / 100)
    bars = ax.barh(df["city_name"], df["humidity"], color=colors)

    ax.set_xlabel("Humedad (%)")
    ax.set_ylabel("Ciudad")
    ax.set_title("Humedad Relativa por Ciudad")
    ax.set_xlim(0, 100)

    # Agregar valores
    for bar, hum in zip(bars, df["humidity"]):
        ax.text(
            bar.get_width() + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{hum}%",
            va="center",
            fontsize=9
        )

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Gráfico guardado en: {save_path}")

    plt.show()


def create_weather_dashboard(df: pd.DataFrame, output_dir: str = "data"):
    """
    Crea un dashboard con múltiples gráficos.

    Args:
        df: DataFrame con datos del clima
        output_dir: Directorio para guardar las imágenes
    """
    Path(output_dir).mkdir(exist_ok=True)

    print("Generando dashboard de clima...")

    plot_current_temperatures(
        df,
        save_path=f"{output_dir}/temperaturas_actuales.png"
    )

    plot_humidity_comparison(
        df,
        save_path=f"{output_dir}/humedad_comparativa.png"
    )

    print("Dashboard generado exitosamente")
