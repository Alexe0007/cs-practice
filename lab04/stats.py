def parse_record(line: str) -> dict:
    city, temperature, date = line.split(";")
    return {"city": city, "temperature": float(temperature), "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    return [parse_record(line) for line in lines if line.strip()]


def average_by_city(records: list[dict]) -> dict:
    total = {}
    count = {}
    for record in records:
        city = record["city"]
        total[city] = total.get(city, 0) + record["temperature"]
        count[city] = count.get(city, 0) + 1
    return {city: total[city] / count[city] for city in total}


def warmest_city(records: list[dict]) -> str:
    averages = average_by_city(records)
    best = ""
    for city in averages:
        if best == "" or averages[city] > averages[best]:
            best = city
    return best
