# main.py
from experiment.benchmark import run_benchmarks_for_size
from experiment.results import print_results, save_results_to_csv


def main():
    # Tamaños pensados para que la recursiva no explote
    sizes = [5, 8, 10, 12, 14, 16]  # incluso 18 si ves que va bien

    all_results = []

    for n in sizes:
        print(f"\n>>> Ejecutando benchmarks para n = {n}...")
        resultados_n = run_benchmarks_for_size(
            n,
            num_instances=3,  # menos instancias para ir rápido
            reps=2            # menos repeticiones medias
        )
        all_results.extend(resultados_n)

    print_results(all_results)
    save_results_to_csv(all_results, "data/benchmarks/lcs_recursiva_completa.csv")


if __name__ == "__main__":
    main()
    