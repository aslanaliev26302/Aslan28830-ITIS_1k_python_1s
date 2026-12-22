def build_triangle(base: int) -> list[str]:
    lines = []
    for width in range(1, base + 1, 2):
        lines.append(" " * ((base - width) // 2) + "*" * width)
    return lines


def main() -> None:
    raw = input("Введите основание треугольника: ").strip()
    if not raw.isdecimal() or int(raw) % 2 == 0:
        print("Основание должно быть нечётным положительным числом.")
        return
    print("\n".join(build_triangle(int(raw))))


if __name__ == "__main__":
    main()
