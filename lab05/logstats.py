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

def top_errors(lines, n: int) -> list:
    error_messages = {}
    for line in lines:
        try:
            event = parse_event(line)
            if event["level"] == "ERROR":
                msg = event["message"]
                error_messages[msg] = error_messages.get(msg, 0) + 1
        except ValueError:
            pass
    sorted_errors = sorted(error_messages.items(), key=lambda x: (-x[1], x[0]))
    return sorted_errors[:n]

def format_report(counts: dict, errors: list) -> str:
    lines = ["Отчёт по журналу", ""]
    for level in sorted(counts.keys()):
        lines.append(f"{level}: {counts[level]}")
    lines.append("")
    lines.append("Частые ошибки:")
    for msg, count in errors:
        lines.append(f"- {msg} — {count}")
    return "\n".join(lines) + "\n"
