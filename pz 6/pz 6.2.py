import random


def count_unique_elements(a):
    """Считает количество уникальных элементов в упорядоченном списке."""
    if not a:
        return 0

    count = 1  # Первый элемент точно уникален
    for i in range(1, len(a)):
        if a[i] != a[i - 1]:
            count += 1
    return count


while True:
    try:
        n = int(input("Введите размер списка N: "))
        if n <= 0:
            raise ValueError("Размер должен быть больше 0.")
        break
    except ValueError as e:
        print(f"Ошибка: {e}. Попробуйте снова.")

# Генерация и сортировка списка (например, по возрастанию)
original_list = [random.randint(1, 10) for _ in range(n)]
original_list.sort()

print("Исходный (упорядоченный) список:", original_list)
unique_count = count_unique_elements(original_list)
print("Количество различных элементов:", unique_count)