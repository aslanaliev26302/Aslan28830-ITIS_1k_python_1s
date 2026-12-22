"""ДЗ, программа 2: «Список покупок».

Ожидаемый вывод:
2
-1
['хлеб', 'сыр', 'яблоки']
['молоко', 'яблоки']
Всего: 5 товаров
"""


def find_index(items: list[str], target: str) -> int:
    """Возвращает индекс первого вхождения target или -1, если его нет."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def remove_all(items: list[str], target: str) -> list[str]:
    """Возвращает новый список без элементов, равных target."""
    result = []
    for item in items:
        if item != target:
            result.append(item)
    return result


def get_last(items: list[str], n: int) -> list[str]:
    """Возвращает последние n элементов списка (n >= 1)."""
    return items[-n:]


def main() -> None:
    """Демонстрирует работу функций на списке покупок."""
    shopping = ["хлеб", "молоко", "сыр", "молоко", "яблоки"]
    print(find_index(shopping, "сыр"))
    print(find_index(shopping, "кефир"))
    print(remove_all(shopping, "молоко"))
    print(get_last(shopping, 2))
    print(f"Всего: {len(shopping)} товаров")


main()
