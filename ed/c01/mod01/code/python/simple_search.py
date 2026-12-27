"""Implementações iterativa e recursiva de Busca Simples (Linear)."""


def simple_search_iter(arr: list[int], target: int) -> int | None:
    """Busca simples iterativa. Tempo: O(n) | Espaço: O(1)."""
    for index, guess in enumerate(arr):
        if target == guess:
            return index

    return None


def simple_search_rec(arr: list[int], target: int, index: int = 0) -> int | None:
    """Busca simples recursiva. Tempo: O(n) | Espaço: O(n)."""
    if index >= len(arr):
        return None

    if target == arr[index]:
        return index

    return simple_search_rec(arr, target, index + 1)


if __name__ == "__main__":
    arr_test = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

    assert simple_search_iter(arr_test, 23) == 5
    assert simple_search_rec(arr_test, 23) == 5
    assert simple_search_iter(arr_test, 2) == 0
    assert simple_search_rec(arr_test, 91) == 9
    assert simple_search_iter(arr_test, 10) is None
    assert simple_search_rec(arr_test, 10) is None
    assert simple_search_iter([], 5) is None
    assert simple_search_rec([], 5) is None

    print("OK")
