#Число Фибоначчи в заданном диапазоне
try:
    start = int(input("Введите начало диапазона: "))
    end = int(input("Введите конец диапазона: "))

    if start > end:
        print("Ошибка: начало диапазона не может быть больше конца.")
    else:
        a, b = 0, 1
        found = []

        while a <= end:
            if a >= start:
                found.append(a)
            a, b = b, a + b

        if found:
            print(*(found))
        else:
            print("В заданном диапазоне нет чисел Фибоначчи")

except ValueError:
    print("Ошибка: вводите только целые числа")
