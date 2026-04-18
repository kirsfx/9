def numnum(n):
    return n % 3 == 0
num = int(input("Введите число: "))
if numnum(num):
    print("Делится на 3")
else:
    print("Не делится на 3")