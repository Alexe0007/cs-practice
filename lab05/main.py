from pathlib import Path

from logstats import count_levels, format_report, top_errors


def main():
    name = input().strip()
    path = Path(name)
    if not path.exists():
        fallback = Path(__file__).with_name(name)
        if fallback.exists():
            path = fallback

    with open(path, encoding="utf-8") as log:
        counts = count_levels(log)
    with open(path, encoding="utf-8") as log:
        errors = top_errors(log, 3)

    total = sum(counts.values())
    error_count = counts.get("ERROR", 0)
    broken = counts.get("BROKEN", 0)

    print(total)
    print(error_count)
    print(broken)

    report = format_report(counts, errors)
    with open(Path(__file__).with_name("report.txt"), "w", encoding="utf-8", newline="\n") as out:
        out.write(report)


if __name__ == "__main__":
    main()
