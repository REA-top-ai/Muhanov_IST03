correct_answers = ['A', 'C', 'A', 'A', 'D', 'B', 'C', 'A', 'C', 'B', 'A', 'D', 'C', 'A', 'D', 'C', 'B', 'B', 'D', 'A']

file = open('student_solution.txt', 'r')
st_an = []
for line in file:
    an = line.strip().upper()
    if an:
        st_an.append(an)
file.close()

verno = 0
neverno = []

for i in range(20):
    if st_an[i] == correct_answers[i]:
        verno += 1
    else:
        neverno.append(i + 1)

if verno >= 15:
    print("Результат: Экзамен сдан")
else:
    print("Результат: Экзамен не сдан")

print(f"Количество правильных ответов: {verno}")
print(f"Количество неправильных ответов: {20 - verno}")