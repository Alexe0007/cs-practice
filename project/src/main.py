from charts import make_charts
from analysis import get_answers
from load_data import ROOT, load_data
from numpy_analysis import numpy_answers


def main():
    rows = load_data()
    answers = get_answers(rows) + numpy_answers(rows)
    text = "\n".join(answers) + "\n"
    print(text, end="")
    make_charts(rows)
    folder = ROOT / "results"
    folder.mkdir(exist_ok=True)
    (folder / "answers.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
