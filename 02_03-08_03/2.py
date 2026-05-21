days = int(input("\nВведите количество дней: "))

print(f"{'-'*27}")
print(f"{'День'} {'Заработок за день'}")


kopiki = 0
pay_day = 1
print(f"{'-'*27}")
for day in range(1, days + 1):
    print(f"{day}     {pay_day / 100} руб.")
    print(f"{'-'*27}")

    kopiki += pay_day
    pay_day *= 2

rubliki = kopiki / 100
print(f"Итоговая сумма: {rubliki} руб.")
print(f"{'-'*27}")