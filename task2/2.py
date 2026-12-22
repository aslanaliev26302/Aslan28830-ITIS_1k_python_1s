import random


def predict_fate(practice_score: int, semester_score: int) -> str:
    if not 0 <= practice_score <= 50:
        return "Ошибка: практика должна быть от 0 до 50!"
    if not 0 <= semester_score <= 50:
        return "Ошибка: семестр должен быть от 0 до 50!"

    total = practice_score + semester_score
    if total <= 55:
        phrases = ["Допка ждёт тебя.", "Каникулы отменяются."]
    elif total <= 71:
        phrases = ["Тройбан, зато твой.", "Прошёл по краю, но прошёл."]
    elif total <= 86:
        phrases = ["Крепкая четвёрка!", "До отлично оставалось чуть-чуть."]
    else:
        phrases = ["Отлично! Легенда ИТИСа.", "Идеально! Ты вообще спал?"]

    return random.choice(phrases)


practice = int(input("Баллы за практику: "))
semester = int(input("Баллы за семестр: "))
print(predict_fate(practice, semester))
