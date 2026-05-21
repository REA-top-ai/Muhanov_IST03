coin_5 = int(input("\nСколько монет по 5 копеек? "))
coin_10 = int(input("5Сколько монет по 10 копеек? "))
coin_50 = int(input("Сколько монет по 50 копеек? "))
total = (coin_5 * 5) + (coin_10 * 10) + (coin_50 * 50)

rub = 100
if total == rub:
    print("\nПоздравляем! Вы собрали ровно один рубль!\n")
elif total > rub:
    ost = total - rub
    print(f"\nПеребор! Сумма больше рубля на {ost} коп.\n")
else:
    ost = rub - total
    print(f"\nНедобор! Сумма меньше рубля на {ost} коп.\n")