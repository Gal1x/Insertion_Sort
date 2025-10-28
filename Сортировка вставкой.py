while True:
    try:
        # Вводим числа через пробел
        numbers = input("Введите числа через пробел: ")
        
        # Преобразуем в числа
        arr = [float(x) for x in numbers.split()]
        break
        
    except ValueError:
        print("Ошибка! Пожалуйста, вводите только числа. Попробуйте снова.")

# Сортировка вставками
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key

# Выводим результат
print("\nОтсортированный массив:", arr)