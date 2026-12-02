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

# Задание 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)
print("Первые три строки:\n", matrix[:3])
print("Последние две строки:\n", matrix[-2:])
print("Первые два столбца:\n", matrix[:, :2])
print("Фрагмент (строки 1-3, столбцы 2-4):\n", matrix[1:4, 2:5])
print("Блок 2x2 в правом нижнем углу:\n", matrix[-2:, -2:])
print("Форма блока:", matrix[-2:, -2:].shape)

# Задание 5. Изменение массива с помощью срезов
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector после изменения:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix:\n", small_matrix)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1
print("changed_hours:", changed_hours)
print("hours:", hours)
# Используем copy(), чтобы не изменить исходный массив hours.
# Если изменить срез без copy(), изменения затронут оригинал.

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:\n", changed_matrix)
print("matrix:\n", matrix)

# Задание 6. Изменение формы
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T
print("numbers:", numbers)
print("table:\n", table)
print("transposed:\n", transposed)
# reshape(3, 4) работает, потому что 12 элементов можно разложить в 3 строки по 4.
# reshape(5, 3) вызовет ошибку, так как 5 * 3 = 15, а элементов всего 12.

