import csv
import re


def parse_minute(text):
    # "90'+1" -> 91, "65'" -> 65
    m = re.match(r"(\d+)'(?:\+(\d+))?", text.strip())
    return int(m.group(1)) + (int(m.group(2)) if m.group(2) else 0)


def load_csv(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            _, month, yy = r["Date"].split("/")
            home, away = map(int, r["Result"].split(":"))
            # Result записан как хозяева:гости
            team, opp = (home, away) if r["Venue"] == "Home" else (away, home)
            rows.append({
                "tournament": r["Tournament"].strip(),
                "club": r["Club"].strip(),
                "opponent": r["Opponent"].strip(),
                "venue": r["Venue"].strip(),
                "position": r["Position"].strip(),
                "year": 2000 + int(yy),
                "month": int(month),
                "minute": parse_minute(r["Minute"]),
                "team_goals": team,
                "opp_goals": opp,
            })
    return rows


if __name__ == "__main__":
    import os
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = load_csv(os.path.join(base, "data", "source.csv"))
    print("Строк:", len(data))
    print("Первая строка:", data[0])