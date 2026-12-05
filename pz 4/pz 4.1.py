while True:
    try:
        A = float(input("Введите вещественное число A: "))
        break
    except ValueError:
        print("Ошибка: нужно ввести число. Попробуйте снова.")

while True:
    try:
        N = int(input("Введите целое число N (>0): "))
        if N <= 0:
            print("Ошибка: N должно быть больше 0.")
            continue
        break
    except ValueError:
        print("Ошибка: нужно ввести целое число. Попробуйте снова.")

total = 1
current_power = 1

for _ in range(N):
    current_power *= A
    total += current_power

print("Сумма:", total)