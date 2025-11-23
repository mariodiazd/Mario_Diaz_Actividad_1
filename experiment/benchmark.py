import time
import tracemalloc

from algorithms import lcs_recursive, lcs_hirschberg, lcs_dp
from .generator import generate_string


def medir_algoritmo(func, x: str, y: str, reps: int = 3):
    """Mide tiempo medio y memoria pico de un algoritmo sobre (x, y)."""
    tiempos = []
    memoria_pico = 0

    for _ in range(reps):
        tracemalloc.start()
        start = time.perf_counter()
        try:
            res = func(x, y)
        except RecursionError:
            res = None
        end = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        tiempos.append(end - start)
        memoria_pico = max(memoria_pico, peak)

    tiempo_medio = sum(tiempos) / len(tiempos)
    return res, tiempo_medio, memoria_pico


def run_benchmarks_for_size(n: int, num_instances: int = 5, reps: int = 3):
    results = []

    for instance_id in range(1, num_instances + 1):
        x = generate_string(n)
        y = generate_string(n)

        for name, func in [
            ("recursivo", lcs_recursive.lcs_length),
            ("hirschberg", lcs_hirschberg.lcs_length),
            ("dinamico", lcs_dp.lcs_length),
        ]:
            res, tiempo_medio, memoria_pico = medir_algoritmo(func, x, y, reps=reps)

            results.append({
                "n": n,
                "instance": instance_id,
                "algoritmo": name,
                "lcs_length": res,
                "tiempo_medio": tiempo_medio,
                "memoria_pico": memoria_pico,
            })

    return results
