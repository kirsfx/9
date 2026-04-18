import random
errors = 0
correct = 0
while errors < 3:
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    answer = int(input(f"{a} + {b} = "))
    if answer == a + b:
        print("Правильно!")
        correct += 1
    else:
        print("Ответ неверный")
        errors += 1
print("Игра окончена.")
print("Правильных ответов:", correct)