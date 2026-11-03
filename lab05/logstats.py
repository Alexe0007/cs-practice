LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line: str) -> dict:
    parts = line.split(maxsplit=2)
    if len(parts) != 3:
        raise ValueError("Ожидалось: время уровень сообщение")
    time, level, message = parts
    if level not in LEVELS:
        raise ValueError(f"Неизвестный уровень: {level}")
    message = message.strip()
    if not message:
        raise ValueError("Пустое сообщение")
    return {"time": time, "level": level, "message": message}


def count_levels(lines) -> dict:
    counts = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
        except ValueError:
            counts["BROKEN"] = counts.get("BROKEN", 0) + 1
            continue
        level = event["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts
