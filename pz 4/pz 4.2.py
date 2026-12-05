while True:
    try:
        N = int(input("Введите N (степень числа 2, N > 0): "))
        if N <= 0:
            print("Ошибка: N должно быть больше 0.")
            continue
        break
    except ValueError:
        print("Ошибка: нужно ввести целое число. Попробуйте снова.")

k = 0
temp = N

while temp > 1:
    temp //= 2
    k += 1

print("Показатель степени K =", k)