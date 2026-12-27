"""Benchmark comparativo: Busca Simples vs. Binária e Iteração vs. Recursão."""

import time
import tracemalloc
from collections.abc import Callable

from binary_search import binary_search_iter, binary_search_rec
from simple_search import simple_search_iter, simple_search_rec


def measure_performance(
    func: Callable, *args
) -> tuple[str, float, float]:
    """Mede o tempo (ms) e o pico de memória (KB) de uma função."""
    tracemalloc.start()
    start_time = time.perf_counter()

    try:
        func(*args)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        return "OK", elapsed_ms, peak_bytes / 1024

    except RecursionError:
        tracemalloc.stop()
        return "CRASH (RecursionError)", 0.0, 0.0


def run_benchmark() -> None:
    """Executa a simulação comparando escala (N) e paradigma (Iterativo vs. Recursivo)."""
    # Tamanhos crescentes para testar escala e o limite da Call Stack (padrão ~1000)
    sizes = [100, 950, 5_000, 1_000_000, 20_000_000]

    header = (
        f"{'Tamanho (N)':<13} | {'Algoritmo':<20} | {'Paradigma':<10} | "
        f"{'Tempo (ms)':<11} | {'Memória (KB)':<13} | {'Status'}"
    )
    print(header)
    print("-" * len(header))

    for n in sizes:
        arr = list(range(n))
        target = n - 1  # Pior caso: elemento na última posição
        last = n - 1

        scenarios = [
            ("Busca Simples", "Iterativo", simple_search_iter, (arr, target)),
            ("Busca Simples", "Recursivo", simple_search_rec, (arr, target)),
            ("Busca Binária", "Iterativo", binary_search_iter, (arr, target)),
            ("Busca Binária", "Recursivo", binary_search_rec, (arr, target, 0, last)),
        ]

        for name, paradigm, func, args in scenarios:
            status, elapsed_ms, peak_kb = measure_performance(func, *args)

            time_str = f"{elapsed_ms:.4f}" if status == "OK" else "-"
            mem_str = f"{peak_kb:.2f}" if status == "OK" else "-"

            print(
                f"{n:<13,} | {name:<20} | {paradigm:<10} | "
                f"{time_str:<11} | {mem_str:<13} | {status}"
            )

        print("-" * len(header))


if __name__ == "__main__":
    run_benchmark()
