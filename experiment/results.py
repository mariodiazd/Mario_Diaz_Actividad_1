# experiment/results.py
import csv
from pathlib import Path


def print_results(results: list):
    """
    Muestra los resultados por consola, agrupados por tamaño y algoritmo.
    """
    if not results:
        print("Sin resultados.")
        return

    # Agrupar por n
    ns = sorted(set(r["n"] for r in results))
    for n in ns:
        print(f"\n=== RESULTADOS PARA n = {n} ===")
        for algo in ["recursivo", "hirschberg", "dinamico"]:
            filas = [r for r in results if r["n"] == n and r["algoritmo"] == algo]
            if not filas:
                continue

            # Tiempo medio (media de instancias) si hay datos válidos
            tiempos = [r["tiempo_medio"] for r in filas if r["tiempo_medio"] is not None]
            mems = [r["memoria_pico"] for r in filas if r["memoria_pico"] is not None]

            tiempo_global = sum(tiempos)/len(tiempos) if tiempos else None
            mem_global = sum(mems)/len(mems) if mems else None

            print(f"- {algo.upper()}: "
                  f"tiempo medio = {tiempo_global if tiempo_global is not None else 'N/A'} s, "
                  f"memoria media = {mem_global if mem_global is not None else 'N/A'} bytes "
                  f"(instancias={len(filas)})")


def save_results_to_csv(results: list, filepath: str = "data/benchmarks/lcs_results.csv"):
    """
    Guarda todos los resultados detallados en un CSV para análisis posterior.
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["n", "instance", "algoritmo", "lcs_length",
                  "tiempo_medio", "memoria_pico"]

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(row)

    print(f"\n[INFO] Resultados guardados en: {path}")
    