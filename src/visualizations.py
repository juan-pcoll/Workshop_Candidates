import matplotlib.pyplot as plt
from analysis import (
    hires_by_technology,
    hires_by_year,
    hires_by_seniority,
    hired_by_country,
    technology_success_rate

)


def plot_hires_by_technology():
    df = hires_by_technology()
    df = df.sort_values("total_hires", ascending=True)

    plt.figure(figsize=(12, 10))
    bars = plt.barh(df["technology"], df["total_hires"])

    plt.title("Hires by Technology", fontsize=16)
    plt.xlabel("Total Hires", fontsize=12)

    # Agregar valores al final de cada barra
    for bar in bars:
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2,
                f'{int(width)}',
                va='center')

    plt.tight_layout()
    plt.show()


def plot_hires_by_year():
    df = hires_by_year()

    # Asegurar que year sea entero
    df["year"] = df["year"].astype(int)

    plt.figure(figsize=(10, 6))

    plt.plot(df["year"], df["total_hires"], marker="o")

    plt.title("Hires by Year", fontsize=16)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("Total Hires", fontsize=12)

    # Mostrar valores en cada punto
    for x, y in zip(df["year"], df["total_hires"]):
        plt.text(x, y, f"{int(y)}", ha="center", va="bottom")

    plt.xticks(df["year"])
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    plt.tight_layout()
    plt.show()


def plot_hires_by_seniority():
    df = hires_by_seniority()

    total = df["total_hires"].sum()
    df["percentage"] = (df["total_hires"] / total) * 100

    df = df.sort_values("percentage", ascending=True)

    plt.figure(figsize=(10, 6))
    bars = plt.barh(df["seniority"], df["percentage"])

    plt.title("Hire Distribution by Seniority (%)", fontsize=16)
    plt.xlabel("Percentage of Total Hires")

    for bar in bars:
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2,
                f"{width:.2f}%",
                va="center")

    plt.tight_layout()
    plt.show()


def plot_hired_by_country():
    df = hired_by_country()

    df["year"] = df["year"].astype(int)

    plt.figure(figsize=(10, 6))

    for country in df["country"].unique():
        country_df = df[df["country"] == country]
        plt.plot(
            country_df["year"],
            country_df["total_hires"],
            marker="o",
            label=country
        )

    plt.title("Hires by Country Over Time", fontsize=16)
    plt.xlabel("Year", fontsize=12)
    plt.ylabel("Total Hires", fontsize=12)

    plt.xticks(sorted(df["year"].unique()))
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.legend(title="Country")

    plt.tight_layout()
    plt.show()


import matplotlib.pyplot as plt
import numpy as np

def plot_technology_success_rate():
    df = technology_success_rate()

    # Ordenar por aplicaciones
    df = df.sort_values("total_applications", ascending=True)

    fig, ax = plt.subplots(figsize=(12, 10))

    bar_width = 0.4
    y_positions = np.arange(len(df))

    bars_app = ax.barh(
        y_positions - bar_width/2,
        df["total_applications"],
        height=bar_width,
        label="Total Applications"
    )

    bars_hires = ax.barh(
        y_positions + bar_width/2,
        df["total_hires"],
        height=bar_width,
        label="Total Hires"
    )

    # =============================
    # Agregar valores al frente
    # =============================

    ax.bar_label(bars_app, fmt='{:,.0f}', padding=3)
    ax.bar_label(bars_hires, fmt='{:,.0f}', padding=3)

    # =============================
    # Formato de ejes
    # =============================

    ax.set_yticks(y_positions)
    ax.set_yticklabels(df["technology"])

    ax.set_title("Applications vs Hires by Technology", fontsize=16)
    ax.set_xlabel("Count")

    # Xticks más frecuentes
    max_value = max(df["total_applications"].max(), df["total_hires"].max())
    ax.set_xticks(np.arange(0, max_value + 500, 250))

    # Grid más limpio
    ax.grid(axis='x', linestyle='--', alpha=0.4)
    ax.set_axisbelow(True)

    ax.legend()

    plt.tight_layout()
    plt.show()