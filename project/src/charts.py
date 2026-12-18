import matplotlib.pyplot as plt

from analysis import count_by
from load_data import ROOT


def save_chart(fig, ax, title, xlabel, ylabel, name):
    ax.set_title(title, pad=12)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def make_charts(rows):
    (ROOT / "charts").mkdir(exist_ok=True)
    counts = count_by(rows, "launch_year")
    years = sorted(counts)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(years, [counts[y] for y in years], color="#215b9e")
    save_chart(fig, ax, "Космические запуски по годам",
               "Год", "Число запусков", "years.png")

    countries = count_by(rows, "state_code")
    top = sorted(countries, key=countries.get, reverse=True)[:7]
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(top, [countries[c] for c in top], color="#188477")
    ax.bar_label(bars, padding=3)
    ax.set_ylim(bottom=0, top=max(countries.values()) * 1.12)
    save_chart(fig, ax, "Семь стран с наибольшим числом запусков",
               "Код страны", "Число запусков", "countries.png")

    launch_years = [r["launch_year"] for r in rows]
    fig, ax = plt.subplots(figsize=(8, 4))
    limits = list(range(1955, 2021, 5))
    ax.hist(launch_years, bins=limits, color="#215b9e", edgecolor="white")
    ax.set_xticks(limits)
    save_chart(fig, ax, "Распределение запусков по пятилетиям (1957–2018)",
               "Год начала интервала", "Число запусков", "histogram.png")

    dates = [r["JD"] for r in rows]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(launch_years, dates, s=9, color="#188477")
    ax.ticklabel_format(axis="y", style="plain", useOffset=False)
    i = dates.index(max(dates))
    ax.annotate("Дата выбивается из общего ряда",
                (launch_years[i], dates[i]), xytext=(-245, -20),
                textcoords="offset points", arrowprops={"arrowstyle": "->"})
    save_chart(fig, ax, "Проверка дат космических запусков",
               "Год запуска", "Юлианская дата, дни", "dates.png")
