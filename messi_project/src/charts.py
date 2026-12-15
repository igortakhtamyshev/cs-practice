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

def bar_by_tournament(by_tournament):
    items = sorted(by_tournament.items(), key=lambda x: -x[1])
    names = []
    goals = []
    for name, count in items:
        names.append(name)
        goals.append(count)

    fig, ax = plt.subplots()
    ax.bar(names, goals)
    ax.set_ylim(bottom=0)
    ax.set_title("Голы Месси по турнирам")
    ax.set_xlabel("Турнир")
    ax.set_ylabel("Количество голов")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.savefig(os.path.join(CHARTS_DIR, "goals_by_tournament.png"), dpi=160, bbox_inches="tight")

def histogram_minutes(minutes):
    fig, ax = plt.subplots()
    ax.hist(minutes, bins=range(0, 115, 5), edgecolor="black")
    ax.set_title("Распределение минут, на которых Месси забивал")
    ax.set_xlabel("Минута матча")
    ax.set_ylabel("Количество голов")
    fig.savefig(os.path.join(CHARTS_DIR, "minutes_histogram.png"), dpi=160, bbox_inches="tight")

def scatter_minute_diff(minutes, diffs):
    fig, ax = plt.subplots()
    ax.scatter(minutes, diffs, alpha=0.3)
    ax.set_title("Минута гола и разница в счёте матча")
    ax.set_xlabel("Минута гола")
    ax.set_ylabel("Разница в счёте (команда - соперник)")
    fig.savefig(os.path.join(CHARTS_DIR, "minute_vs_diff.png"), dpi=160, bbox_inches="tight")