import os
from collections import Counter

from load_data import load_csv

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE, "data", "source.csv")
ANSWERS_PATH = os.path.join(BASE, "results", "answers.txt")


def count_rows(data):
    return len(data)


def mean(data, col):
    return sum(r[col] for r in data) / len(data)


def count_by(data, col):
    return Counter(r[col] for r in data)


def top_category(counts):
    return max(counts, key=counts.get)


def goals_by_year(data):
    return dict(sorted(count_by(data, "year").items()))


def filter_rows(data, col, value):
    return [r for r in data if r[col] == value]


def goal_diff(row):
    return row["team_goals"] - row["opp_goals"]


def mean_goal_diff(data):
    return sum(goal_diff(r) for r in data) / len(data)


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
    for line in lines:
        print(line)
    with open(ANSWERS_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()