# Космические запуски с 1957 по 2018 год

Солдаев Алексей Игоревич, ЮФУ, ММ-4

**Вопрос исследования.** Какие страны провели больше всего космических запусков, как по годам менялась доля успешных запусков и чем отличались результаты СССР и США за 1957–1991 годы?

## Данные

[Исходный CSV](https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2019/2019-01-15/launches.csv) взят из проекта [TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/master/data/2019/2019-01-15). Таблицу подготовил The Economist на основе базы Джонатана Макдауэлла. Копия лежит в [data/source.csv](data/source.csv).

Одна строка соответствует одному запуску. Для подсчёта я использовал год (launch_year), код страны организации (state_code) и результат (category). Код SU обозначает СССР, US — США, RU — Россию. В столбце JD записана дата в виде числа дней по юлианской шкале.

Для каждого запуска я заменяю результат O на 1, а F на 0. Среднее этих чисел умножаю на 100 и получаю процент успешных запусков. СССР и США сравниваю за один период, до конца 1991 года.

## Запуск в PowerShell

Из папки project с установленным Python 3.14 выполните команды

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/main.py
```

Программа выводит расчёты в консоль и заново создаёт [answers.txt](results/answers.txt) и [четыре графика](charts/). Выводы приведены в [отчёте](report.md).

## NumPy

В [numpy_analysis.py](src/numpy_analysis.py) выражение `years > years.mean()` сравнивает каждый год со средним. По полученной маске `years[years > years.mean()]` выбирает годы запусков после среднего года. Один год может встречаться много раз, поэтому длина результата равна числу запусков. Срез `table[:3, :2]` показывает первые три строки и два столбца.

## Дашборд

[Ссылка на Yandex DataLens](dashboard/LINK.txt) · [Скриншот](dashboard/dashboard.png)
