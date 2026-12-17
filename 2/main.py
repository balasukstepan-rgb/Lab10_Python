import my_functions as mf

# Завдання 615
print("--- Об'єднання двох слів ---")
word1 = input("Введіть перше слово: ")
word2 = input("Введіть друге слово: ")
mf.words(word1, word2)

# Завдання 630
print("--- Добуток елементів списку ---")
numbers = list(map(int, input("Введіть числа через пропуск: ").split()))
print(mf.list1(numbers))

# Завдання 650
print("--- Підрахунок слів у реченні ---")
text = input("Введіть речення: ")
print(mf.count_words(text))

# Завдання 665
print("--- Сортування рядка у зворотному порядку ---")
line = input("Введіть рядок для сортування: ")
print("Результат:", mf.sort_reverse(line))

# Завдання 687
print("--- Кури і кролики ---")
heads, legs = map(int, input("Введіть кількість голів і ніг через пропуск: ").split())
print(mf.k(heads, legs))
