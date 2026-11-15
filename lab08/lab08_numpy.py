import numpy as np


# 1. Создание массивов
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3, dtype=int)

print("hours:", hours)
print("shape, ndim, size, dtype:", hours.shape, hours.ndim, hours.size, hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# 2. Индексы и срезы вектора
print("Third element:", hours[2])
print("Last element:", hours[-1])
print("Indices 2 to 5:", hours[2:6])
print("Every other element:", hours[::2])
print("Reversed:", hours[::-1])


# 3. Строки и столбцы
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Temperatures shape, ndim, size:",
      temperatures.shape, temperatures.ndim, temperatures.size)
print("Second row, third column:", temperatures[1, 2])
print("First row:", temperatures[0])
print("Last column:", temperatures[:, -1])
print("First two rows without first column:\n", temperatures[:2, 1:])
center = temperatures[:2, 1:3]
print("Temperature block:\n", center, "\nShape:", center.shape)

# 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)
first_rows = matrix[:3, :]
last_rows = matrix[-2:, :]
first_columns = matrix[:, :2]
middle_right = matrix[1:4, 2:5]
bottom_right = matrix[-2:, -2:]

print("First three rows:\n", first_rows, "\nShape:", first_rows.shape)
print("Last two rows:\n", last_rows, "\nShape:", last_rows.shape)
print("First two columns:\n", first_columns, "\nShape:", first_columns.shape)
print("Rows 1 to 3, columns 2 to 4:\n", middle_right, "\nShape:", middle_right.shape)
print("Bottom-right block:\n", bottom_right, "\nShape:", bottom_right.shape)

# 5. Изменение срезами
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

# .copy() создаёт независимый массив. Простое присваивание оставит ссылку
# на тот же массив, и изменения затронут исходные данные.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("Changed hours:", changed_hours)
print("Original hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("Changed matrix:\n", changed_matrix)
print("Original matrix:\n", matrix)

# 6. Изменение формы
numbers = np.arange(12)
# В массиве 12 элементов. Форма (3, 4) вмещает 12, а (5, 3) требует 15.
table = numbers.reshape(3, 4)
transposed = table.T
print("Numbers shape:", numbers.shape)
print("Table shape:", table.shape)
print("Transposed shape:", transposed.shape)
