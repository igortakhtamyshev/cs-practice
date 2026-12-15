import os

import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS_DIR = os.path.join(BASE, "charts")


def line_by_year(goals_by_year):
    years = list(goals_by_year.keys())
    goals = list(goals_by_year.values())

    fig, ax = plt.subplots()
    ax.plot(years, goals, marker="o")
    ax.set_title("Голы Месси по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Количество голов")
    fig.savefig(os.path.join(CHARTS_DIR, "goals_by_year.png"), dpi=160, bbox_inches="tight")