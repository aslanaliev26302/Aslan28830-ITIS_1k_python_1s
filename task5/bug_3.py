"""ДЗ, программа 3: «Температура за неделю».

Программа не падает, но результаты неверные. Traceback не будет — ищите отладчиком.
Ожидаемый вывод:
4
3
19.25
"""


def count_above(values: list[int], limit: int) -> int:
    """Считает, сколько значений строго больше limit."""
    count = 0
    for v in values:
        if v > limit:
            count += 1
    return count


def max_streak(values: list[int], limit: int) -> int:
    """Возвращает длину самой длинной серии подряд идущих значений больше limit."""
    best = 0
    current = 0
    for v in values:
        if v > limit:
            current += 1
        else:
            if current > best:
                best = current
            current = 0
    return max(best, current)


def average(values: list[int]) -> float:
    """Возвращает среднее значение списка."""
    return sum(values) / len(values)


def main() -> None:
    """Печатает статистику по температуре."""
    temps = [12, 18, 21, 19, 14, 22, 25, 23]
    print(count_above(temps, 20))
    print(max_streak(temps, 20))
    print(average(temps))


main()
