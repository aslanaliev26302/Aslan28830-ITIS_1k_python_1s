numbers = [5, 10, 2, 8, 32]

minimum = numbers[0]
maximum = numbers[0]
total = 0

for number in numbers:
    if number < minimum:
        minimum = number

    if number > maximum:
        maximum = number

    total = total + number

average = total / len(numbers)

print("Минимум:", minimum)
print("Максимум:", maximum)
print("Среднее:", average)
