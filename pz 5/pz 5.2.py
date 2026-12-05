# Вариант 15. Задание 2.
# Дан прямоугольник со сторонами A и B. Функция находит,
# на сколько квадратов можно разрезать прямоугольник.

def count_squares(a, b):
    s = 0  # счетчик квадратов
    while a != b:
        if a > b:
            a -= b
        else:
            b -= a
        s += 1
    return s + 1  # +1 последний оставшийся квадрат


a = input("Введите сторону A: ")
while type(a) != int:  # обработка исключений
    try:
        a = int(a)
        if a <= 0:  # сторона должна быть натуральной
            raise ValueError
    except ValueError:
        print("Неправильно ввели! Нужно натуральное число.")
        a = input("Введите сторону A: ")

b = input("Введите сторону B: ")
while type(b) != int:
    try:
        b = int(b)
        if b <= 0:
            raise ValueError
    except ValueError:
        print("Неправильно ввели! Нужно натуральное число.")
        b = input("Введите сторону B: ")

result = count_squares(a, b)
print("Количество квадратов:", result)