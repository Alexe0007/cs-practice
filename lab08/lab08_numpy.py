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
