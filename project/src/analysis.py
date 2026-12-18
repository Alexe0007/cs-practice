def count_by(rows, field):
    counts = {}
    for row in rows:
        key = row[field]
        counts[key] = counts.get(key, 0) + 1
    return counts


def success_rate(rows):
    results = []
    for row in rows:
        if row["category"] == "O":
            results.append(1)
        else:
            results.append(0)
    return 100 * sum(results) / len(results)


def get_answers(rows):
    countries = count_by(rows, "state_code")
    years = count_by(rows, "launch_year")
    leader = max(countries, key=countries.get)
    peak = max(years, key=years.get)
    average = sum(row["launch_year"] for row in rows) / len(rows)

    answers = [
        f"Всего запусков: {len(rows)}",
        f"Средний год запуска: {average:.2f}",
        f"Больше всего запусков: {leader} — {countries[leader]}",
        f"Самый активный год: {peak} — {years[peak]}",
        f"Успешных запусков: {count_by(rows, 'category')['O']}",
        f"Доля успешных запусков: {success_rate(rows):.2f}%",
        "",
        "Сравнение за 1957–1991 годы:",
    ]
    for code in ["SU", "US"]:
        group = [r for r in rows if r["state_code"] == code
                 and 1957 <= r["launch_year"] <= 1991]
        answers.append(f"{code}: {len(group)} запусков, успешно {success_rate(group):.2f}%")

    answers.append("\nГод — количество запусков — доля успешных:")
    for year in sorted(years):
        group = [r for r in rows if r["launch_year"] == year]
        answers.append(f"{year} — {years[year]} — {success_rate(group):.2f}%")
    return answers
