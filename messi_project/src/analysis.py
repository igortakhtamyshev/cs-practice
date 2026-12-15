import os
from collections import Counter

import os

import numpy as np

from load_data import load_csv

from load_data import load_csv
import charts


BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE, "data", "source.csv")
ANSWERS_PATH = os.path.join(BASE, "results", "answers.txt")


def count_rows(data):
    return len(data)


def mean(data, col):
    total = 0
    for r in data:
        total += r[col]
    return total / len(data)


def count_by(data, col):
    counts = {}
    for r in data:
        key = r[col]
        counts[key] = counts.get(key, 0) + 1
    return counts



def top_category(counts):
    best_key = None
    for key in counts:
        if best_key is None or counts[key] > counts[best_key]:
            best_key = key
    return best_key


def goals_by_year(data):
    counts = count_by(data, "year")
    return dict(sorted(counts.items()))


def filter_rows(data, col, value):
    result = []
    for r in data:
        if r[col] == value:
            result.append(r)
    return result


def goal_diff(row):
    return row["team_goals"] - row["opp_goals"]


def mean_goal_diff(data):
    total = 0
    for r in data:
        total += goal_diff(r)
    return total / len(data)

def numpy_block(data):
    # 1. массив минут голов
    values = np.array([r["minute"] for r in data])
    above_average = values[values > values.mean()]
    # 2. таблица из двух числовых столбцов: минута и разница в счёте
    table = np.array([[r["minute"], goal_diff(r)] for r in data])
    return [
        f"NumPy: форма массива минут: {values.shape}",
        f"NumPy: среднее = {values.mean():.1f}, максимум = {values.max()}",
        f"NumPy: голов выше средней минуты: {len(above_average)}",
        f"NumPy: форма таблицы (минута, разница): {table.shape}",
        f"NumPy: срез table[:3, :2] = {table[:3, :2].tolist()}",
    ]


def main():
    data = load_csv(CSV_PATH)

    n = count_rows(data)
    avg_minute = mean(data, "minute")
    by_tournament = count_by(data, "tournament")
    best_tournament = top_category(by_tournament)
    by_year = goals_by_year(data)
    best_year = top_category(by_year)
    home = filter_rows(data, "venue", "Home")
    away = filter_rows(data, "venue", "Away")
    diff = mean_goal_diff(data)

    lines = [
        f"Строк в файле: {n}",
        f"Средняя минута гола: {avg_minute:.1f}",
        f"Турнир с наибольшим числом голов: {best_tournament} ({by_tournament[best_tournament]})",
        f"Больше всего голов за год: {best_year} ({by_year[best_year]})",
        f"Голов дома: {len(home)}, в гостях: {len(away)}",
        f"Средняя минута гола дома: {mean(home, 'minute'):.1f}, в гостях: {mean(away, 'minute'):.1f}",
        f"Средняя разница в счёте матча (голы команды - голы соперника): {diff:.2f}",
    ]

    lines += numpy_block(data)

    for line in lines:
        print(line)

    minutes = []
    diffs = []
    for r in data:
        minutes.append(r["minute"])
        diffs.append(goal_diff(r))

    charts.line_by_year(by_year)
    charts.bar_by_tournament(by_tournament)
    charts.histogram_minutes(minutes)
    charts.scatter_minute_diff(minutes, diffs)

    with open(ANSWERS_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()