"""ДЗ, программа 1: «Оценки группы».

Шкала: 86–100 — отлично, 71–85 — хорошо, 56–70 — удовлетворительно, 0–55 — неудовлетворительно.
Для проверки введите: 90 71 56 40 86
Ожидаемый вывод:
{'отлично': 2, 'хорошо': 1, 'удовлетворительно': 1, 'неудовлетворительно': 1}
Средний балл: 68.6
"""


def to_grade(score: int) -> str:
    """Переводит балл 0–100 в оценку."""
    if score >= 86:
        return "отлично"
    elif score >= 71:
        return "хорошо"
    elif score >= 56:
        return "удовлетворительно"
    else:
        return "неудовлетворительно"


def count_grades(scores: list[int]) -> dict[str, int]:
    """Считает, сколько раз встречается каждая оценка."""
    counts = {}
    for s in scores:
        grade = to_grade(s)
        counts[grade] = counts.get(grade, 0) + 1
    return counts


def main() -> None:
    """Считывает баллы и печатает статистику."""
    raw = input("Баллы через пробел: ")
    scores = [int(x) for x in raw.split()]
    print(count_grades(scores))
    print("Средний балл:", sum(scores) / len(scores))


main()
