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

    travel_minutes = np.array([
        8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
        18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
        28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
    ])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(travel_minutes, bins=6, edgecolor="white")
    ax.set(title="Время на дорогу до университета",
           xlabel="Время, мин", ylabel="Число студентов")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    save_chart(fig, "03_travel_time.png")

    study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
    test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(study_hours, test_score, s=70, alpha=0.7)
    ax.set(title="Подготовка и результат теста",
           xlabel="Подготовка, часы", ylabel="Баллы")
    save_chart(fig, "04_study_score.png")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    library_chart(axes[0])
    courses_chart(axes[1])
    fig.suptitle("Данные студенческого кампуса")
    save_chart(fig, "05_two_panels.png")


if __name__ == "__main__":
    main()
