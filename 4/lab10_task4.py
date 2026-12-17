def F9(L, K):
    """Створює і повертає список спільних елементів списків L і K."""
    result = []
    for x in L:
        if x in K and x not in result:
            result.append(x)
    return result
