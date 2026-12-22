
journal = {
    "Иванов": [8, 9, 7, 10],
    "Петров": [4, 6, 5, 7],
    "Сидоров": [9, 10, 8, 9],
    "Смирнов": [3, 4, 5, 6]
}


def average(scores: list[int]) -> float:
    if len(scores) == 0:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def rating(journal: dict) -> list[tuple[str, float]]:
    result = []
    for name, scores in journal.items():
        result.append((name, average(scores)))
    return sorted(result, key=lambda x: x[1], reverse=True)


def best_student(journal: dict) -> tuple[str, float]:
    students = rating(journal)
    if len(students) == 0:
        return ("", 0.0)
    return students[0]


def unique_scores(journal: dict) -> set[int]:
    result = set()
    for scores in journal.values():
        result.update(scores)
    return result


def add_score(journal: dict, name: str, score: int) -> None:
    if score < 0 or score > 10:
        print("Ошибка: оценка должна быть от 0 до 10!")
        return

    if name not in journal:
        journal[name] = []

    journal[name].append(score)


print("Рейтинг:", rating(journal))
print("Лучший студент:", best_student(journal))
print("Уникальные оценки:", unique_scores(journal))

print("Студенты в зоне риска:")
for name, scores in journal.items():
    if any(score < 5 for score in scores):
        print(name)

print("Тип журнала:", type(journal))
print("Тип оценок:", type(journal["Иванов"]))
print("Тип рейтинга:", type(rating(journal)))
print("Тип лучшего студента:", type(best_student(journal)))
print("Тип уникальных оценок:", type(unique_scores(journal)))
