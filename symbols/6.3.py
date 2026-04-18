def mag(day, month, year):
    if day * month == year % 100:
        return True
    else:
        return False
day = int(input("День: "))
month = int(input("Месяц: "))
year = int(input("Год: "))

if mag(day, month, year):
    print("Это магическая дата!")
else:
    print("Не магическая дата")