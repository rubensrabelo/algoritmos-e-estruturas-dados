"""Implementações iterativa e recursiva de Busca Binária."""


def binary_search_iter(arr: list[int], target: int) -> int | None:
    """Busca binária iterativa. Tempo: O(log n) | Espaço: O(1)."""
    lower = 0
    higher = len(arr) - 1

    while lower <= higher:
        middle = (lower + higher) // 2
        guess = arr[middle]

        if target == guess:
            return middle
        elif target > guess:
            lower = middle + 1
        else:
            higher = middle - 1

    return None


def binary_search_rec(arr: list[int], target: int, l: int, h: int) -> int | None:
    """Busca binária recursiva. Tempo: O(log n) | Espaço: O(log n)."""
    if l > h:
        return None

    middle = (l + h) // 2
    guess = arr[middle]

    if target == guess:
        return middle
    elif target > guess:
        return binary_search_rec(arr, target, middle + 1, h)
    else:
        return binary_search_rec(arr, target, l, middle - 1)


if __name__ == "__main__":
    arr_test = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    last = len(arr_test) - 1

    assert binary_search_iter(arr_test, 23) == 5
    assert binary_search_rec(arr_test, 23, 0, last) == 5
    assert binary_search_iter(arr_test, 2) == 0
    assert binary_search_rec(arr_test, 91, 0, last) == 9
    assert binary_search_iter(arr_test, 10) is None
    assert binary_search_rec(arr_test, 10, 0, last) is None
    assert binary_search_iter([], 5) is None
    assert binary_search_rec([], 5, 0, -1) is None

    print("OK")
