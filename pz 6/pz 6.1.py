import random


def create_alternating_list(a):
    """Формирует список: A1, AN, A2, AN-1, ..."""
    result = []
    left = 0
    right = len(a) - 1

    while left <= right:
        # Берем элемент слева (если индексы не совпали)
        if left == right:
            result.append(a[left])
            break

        result.append(a[left])
        result.append(a[right])

        left += 1
        right -= 1

    return result


# Защита от неверного ввода размера массива
while True:
    try:
        n = int(input("Введите размер списка N: "))
        if n <= 0:
            raise ValueError("Размер должен быть больше 0.")
        break
    except ValueError as e:
        print(f"Ошибка: {e}. Попробуйте снова.")

# Создание списка случайными числами
original_list = [random.randint(1, 100) for _ in range(n)]

print("Исходный список:", original_list)
new_list = create_alternating_list(original_list)
print("Результирующий список:", new_list)