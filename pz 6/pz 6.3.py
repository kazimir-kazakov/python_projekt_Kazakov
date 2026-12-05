import random

def shift_left(a):
    """Циклический сдвиг элементов списка влево на 1 позицию."""
    if len(a) > 1:
        first_element = a[0]  # Запоминаем первый элемент
        for i in range(len(a) - 1):
            a[i] = a[i + 1]   # Сдвигаем элементы влево
        a[-1] = first_element # Первый ставим в конец
    return a

while True:
    try:
        n = int(input("Введите размер списка N (не менее 2): "))
        if n < 2:
            raise ValueError("Для сдвига нужно хотя бы 2 элемента.")
        break
    except ValueError as e:
        print(f"Ошибка: {e}. Попробуйте снова.")

original_list = [random.randint(1, 100) for _ in range(n)]
print("Исходный список:", original_list)

shifted_list = shift_left(original_list)
print("Сдвинутый список:", shifted_list)