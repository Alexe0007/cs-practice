import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    with open(ROOT / "data/source.csv", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        row["launch_year"] = int(row["launch_year"])
        row["JD"] = float(row["JD"])
    return rows
