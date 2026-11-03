def parse_record(line: str) -> dict:
    fields = line.split(";")
    if len(fields) != 3:
        raise ValueError("Ожидалось три поля: город;температура;дата")
    city, temperature, date = fields
    city = city.strip()
    date = date.strip()
    if not city or not date:
        raise ValueError("Город и дата не могут быть пустыми")
    try:
        value = float(temperature.strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"Температура не является числом: {temperature!r}") from None
    return {"city": city, "temperature": value, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records


def average_by_city(records: list[dict]) -> dict:
    total = {}
    count = {}
    for record in records:
        city = record["city"]
        total[city] = total.get(city, 0) + record["temperature"]
        count[city] = count.get(city, 0) + 1
    return {city: round(total[city] / count[city], 1) for city in total}


def warmest_city(records: list[dict]) -> str:
    averages = average_by_city(records)
    if not averages:
        return ""
    best = ""
    for city in sorted(averages):
        if best == "" or averages[city] > averages[best]:
            best = city
    return best
