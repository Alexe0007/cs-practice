import numpy as np


def numpy_answers(rows):
    years = np.array([r["launch_year"] for r in rows])
    above_average = years[years > years.mean()]
    table = np.array([[r["launch_year"], r["JD"]] for r in rows])

    return [
        "\nNumPy",
        f"Размер массива годов: {years.shape}",
        f"Среднее: {years.mean():.2f}, максимум: {years.max()}",
        f"Запусков позже среднего года: {len(above_average)}",
        f"Размер таблицы: {table.shape}",
        "Первые три строки (год и юлианская дата):",
        np.array2string(table[:3, :2], suppress_small=True),
    ]
