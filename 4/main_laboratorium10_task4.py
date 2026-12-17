import random
from lab10_task4 import F9

L = [random.randint(-50, 50) for _ in range(100)]
K = [random.randint(-50, 50) for _ in range(100)]

print("Список L:", L)
print("Список K:", K)

common = F9(L, K)
print("Спільні елементи:", common)
