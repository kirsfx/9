def dbun(x):
    return 100 / x
try:
    num = int(input("Введите число: "))
    result = dbun(num)
    print("Результат:", result)
except ValueError:
    print("Ошибка: введено не число")
except ZeroDivisionError:
    print("Ошибка: делить на 0 нельзя")