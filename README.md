base = int(input("Введите основание треугольника: "))

if base <= 0 or base % 2 == 0:
    print("Ошибка: введите положительное нечётное число.")
else:
    for stars in range(1, base + 1, 2):
        spaces = (base - stars) // 2
        print(" " * spaces + "*" * stars)
