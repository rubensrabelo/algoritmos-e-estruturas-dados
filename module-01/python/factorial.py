"""Implementa o cálculo de fatorial de forma recursiva e iterativa."""


def factorial_rec(n: int) -> int:
    """Calcula o fatorial de um número inteiro de forma recursiva."""
    if n == 0:
        return 1
    return n * factorial_rec(n - 1)


def factorial_iter(n: int) -> int:
    """Calcula o fatorial de um número inteiro de forma iterativa."""
    res = 1
    for i in range(1, n+1):
        res *= i
    return res


if __name__ == "__main__":
    for j in range(6):
        print(f"Recursivo - {j}! = {factorial_rec(j)}")
        print(f"Iterativo - {j}! = {factorial_iter(j)}")
