def words(word1, word2):
    """Об'єднує два слова через пропуск і друкує результат."""
    print(f"{word1} {word2}")


def list1(numbers):
    """Повертає добуток усіх елементів списку цілих чисел."""
    n = 1
    for num in numbers:
        n *= num
    return n


def count_words(sentence):
    """Підраховує входження кожного слова в реченні."""
    words_list = sentence.split()
    counts = {}
    for word in words_list:
        counts[word] = counts.get(word, 0) + 1
    return counts


def sort_reverse(text: str) -> str:
    """Сортує рядок у порядку, протилежному алфавітному, без врахування регістру."""
    sorted_chars = sorted(text, key=str.lower, reverse=True)
    return "".join(sorted_chars)


def k(heads: int, legs: int):
    """Повертає кількість курей і кроликів за кількістю голів і ніг."""
    if legs % 2 != 0 or legs < 2 * heads or legs > 4 * heads:
        return "NO SOLUTIONS! NO SOLUTIONS!"

    rabbits = (legs - 2 * heads) // 2
    chickens = heads - rabbits

    return f"{chickens} {rabbits}"