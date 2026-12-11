from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


charts = Path(__file__).resolve().parent / "charts"
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


def library_chart(ax):
    ax.plot(days, visitors, marker="o")
    ax.set(title="Посещения библиотеки за неделю",
           xlabel="День недели", ylabel="Посетители, чел.")
    ax.grid(alpha=0.3)


def courses_chart(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set(title="Запись на факультативы", xlabel="Факультатив",
           ylabel="Студенты, чел.", ylim=(0, 40))


def save_chart(fig, filename):
    fig.tight_layout()
    fig.savefig(charts / filename, dpi=150)
    plt.close(fig)


def main():
    fig, ax = plt.subplots(figsize=(8, 4))
    library_chart(ax)
    save_chart(fig, "01_library.png")

    fig, ax = plt.subplots(figsize=(8, 4))
    courses_chart(ax)
    save_chart(fig, "02_courses.png")


if __name__ == "__main__":
    main()
