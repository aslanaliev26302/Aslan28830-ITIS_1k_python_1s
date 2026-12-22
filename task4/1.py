```python
def build_triangle(base: int) -> list[str]:
    """Возвращает строки равнобедренного треугольника с нечётным основанием."""
    lines = []
    for width in range(1, base + 1, 2):
        lines.append(" " * ((base - width) // 2) + "*" * width)
    return lines


def stats(*numbers: float) -> tuple[float, float, float] | None:
    """Возвращает минимум, максимум и среднее или None, если чисел нет."""
    if not numbers:
        return None
    lowest = highest = numbers[0]
    total = 0.0
    for number in numbers:
        if number < lowest:
            lowest = number
        if number > highest:
            highest = number
        total += number
    return lowest, highest, total / len(numbers)


def clamp(x: float, low: float = 0, high: float = 100) -> float:
    """Ограничивает число x диапазоном от low до high."""
    if x < low:
        return low
    if x > high:
        return high
    return x


def calculate_widths(table: list[list]) -> list[int]:
    """Возвращает ширину каждого столбца по самому длинному значению."""
    widths: list[int] = []
    for row in table:
        for i, value in enumerate(row):
            length = len(str(value))
            if i == len(widths):
                widths.append(length)
            elif length > widths[i]:
                widths[i] = length
    return widths


def format_row(row: list, widths: list[int], sep: str) -> str:
    """Собирает строку таблицы с выравниванием по ширине столбцов."""
    cells = [str(value).ljust(width) for value, width in zip(row, widths)]
    return sep.join(cells)


def print_table(
    rows: list[list], sep: str = " | ", header: list[str] | None = None
) -> None:
    """Печатает таблицу, выравнивая каждый столбец."""
    table = rows if header is None else [header] + rows
    widths = calculate_widths(table)
    for row in table:
        print(format_row(row, widths, sep))


def main() -> None:
    """Считывает основание, печатает треугольник и примеры работы функций."""
    raw = input("Введите основание треугольника: ").strip()
    if raw.isdecimal() and int(raw) % 2 == 1:
        print("\n".join(build_triangle(int(raw))))
    else:
        print("Основание должно быть нечётным положительным числом.")

    print(stats(4, 1, 7))
    print(stats())
    print(clamp(150), clamp(-5), clamp(5, 1, 3))
    print_table([["Анна", 9], ["Константин", 10]], header=["Имя", "Балл"])


if __name__ == "__main__":
    main()
```

Строки в `"""` оставлены, потому что задание требует docstring.
