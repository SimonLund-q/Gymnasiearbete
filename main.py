from algorithms import insertion_sort
from algorithms import selection_sort
from algorithms import shell_sort
from algorithms import heapsort
from algorithms import mergesort
from algorithms import quicksort

from algorithms import generate_sorted_list
from algorithms import generate_random_list
from algorithms import generate_partially_sorted_list


import statistics
import sys
sys.setrecursionlimit(1000000)

# ----------------------------
# EXPERIMENT CONFIGURATION
# ----------------------------

ALGORITHMS = {
    "insertion_sort": insertion_sort,
    "selection_sort": selection_sort,
    "quicksort": quicksort,
    "mergesort": mergesort,
    "heapsort": heapsort,
    "shell_sort": shell_sort,
}

DATASET_TYPES = {
    "random": lambda n: generate_random_list(n),
    "sorted": lambda n: generate_sorted_list(n),
    "partial": lambda n: generate_partially_sorted_list(n, percent_sorted=50),
}

LIST_SIZES = [100, 1000, 10000, 50000, 100000]
RUNS_PER_TEST = 50

OUTPUT_FILE = "sorting_experiment_results.txt"


# ------------------------------------------------------------
# MAIN EXPERIMENT
# ------------------------------------------------------------

def run_experiment():
    with open(OUTPUT_FILE, "w") as f:

        f.write("SORTING ALGORITHM EXPERIMENT RESULTS\n")
        f.write("=" * 60 + "\n\n")

        # Loop through all algorithms
        for alg_name, algorithm in ALGORITHMS.items():
            f.write(f"\n\nALGORITHM: {alg_name}\n")
            f.write("-" * 60 + "\n")

            print(f"\nRunning: {alg_name}")

            # Loop through all dataset sizes
            # Loop through all dataset sizes
            for size in LIST_SIZES:

                # Limit insertion_sort and selection_sort to max size 10k
                if alg_name in ["insertion_sort", "selection_sort"] and size > 10000:
                    f.write(f"\nList size: {size} (skipped — too large for {alg_name})\n")
                    f.write("-" * 20 + "\n")
                    print(f"  Size {size} skipped for {alg_name}")
                    continue

                f.write(f"\nList size: {size}\n")
                f.write("-" * 20 + "\n")

                print(f"  Size {size}...")

                # Loop through dataset types
                for dtype, generator in DATASET_TYPES.items():
                    f.write(f"  Dataset: {dtype}\n")

                    operations_list = []

                    # Run experiment 50 times
                    for run in range(1, RUNS_PER_TEST + 1):
                        data = generator(size)
                        sorted_list, ops = algorithm(data)

                        operations_list.append(ops)

                        # Save each run
                        f.write(f"    Run {run}: {ops} ops\n")

                    # Compute statistics
                    avg_ops = statistics.mean(operations_list)
                    median_ops = statistics.median(operations_list)
                    stdev_ops = statistics.stdev(operations_list) if len(operations_list) > 1 else 0

                    # Save averages
                    f.write(f"    --> Average ops: {avg_ops}\n")
                    f.write(f"    --> Median ops: {median_ops}\n")
                    f.write(f"    --> Std Dev: {stdev_ops}\n\n")

                    print(f"    {dtype} → avg: {avg_ops}")

    print("\n\nExperiment complete! Results saved to:", OUTPUT_FILE)


run_experiment()

