def parse_event(line: str) -> dict:
    line = line.strip()
    if not line:
        raise ValueError("Пустая строка")
    parts = line.split(maxsplit=2)
    if len(parts) < 3:
        raise ValueError("Недостаточно данных в строке")
    return {
        "time": parts[0],
        "level": parts[1],
        "message": parts[2]
    }

def count_levels(lines) -> dict:
    counts = {}
    for line in lines:
        try:
            event = parse_event(line)
            level = event["level"]
            counts[level] = counts.get(level, 0) + 1
        except ValueError:
            counts["BROKEN"] = counts.get("BROKEN", 0) + 1
    return counts
