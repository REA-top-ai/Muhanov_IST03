def magic_square(square):
    chisla = [num for row in square for num in row]
    if sorted(chisla) != list(range(1, 10)):
        return False

    mag_sum = 15

    for row in square:
        if sum(row) != mag_sum:
            return False

    for col in range(3):
        if square[0][col] + square[1][col] + square[2][col] != mag_sum:
            return False

    d1 = square[0][0] + square[1][1] + square[2][2]
    d2 = square[0][2] + square[1][1] + square[2][0]

    return d1 == mag_sum and d2 == mag_sum


print("Введите 3 строки по 3 числа в каждой (от 1 до 9):")
usqr = []

for i in range(3):
    row_input = input(f"Строка {i + 1}: ").split()
    usqr.append([int(x) for x in row_input])

print("\nВаш квадрат:")
for row in usqr:
    print(row)

if magic_square(usqr):
    print("\nЭто магический квадрат Ло Шу!")
else:
    print("\nЭто не магический квадрат Ло Шу.")