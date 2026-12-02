import numpy as np

# Задание 1. Создание векторов и матриц
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("hours shape:", hours.shape)
print("hours ndim:", hours.ndim)
print("hours size:", hours.size)
print("hours dtype:", hours.dtype)

# Задание 2. Индексы и срезы в векторе
print("Последний элемент:", hours[-1])
print("Предпоследний элемент:", hours[-2])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

# Задание 3. Строки и столбцы таблицы
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Вторая строка:", temperatures[1])
print("Третий столбец:", temperatures[:, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
central_fragment = temperatures[0:2, 1:3]
print("Центральный фрагмент:\n", central_fragment)
print("Форма фрагмента:", central_fragment.shape)
