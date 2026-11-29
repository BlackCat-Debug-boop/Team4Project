#had to ask claud ai, to show me and assist on how to create a table and the most efficeint way to generate dataset.
import sys, csv, random

from sorting_algorithms import SAMUEL_SORTS
from dewayne_algorithms import bubble_sort
from escatell_algorthims import escatell_quicksort

sys.setrecursionlimit(20000)

def generate_dataset(kind, size, seed=4110):
    random.seed(seed)
    if kind == "random":
        return [random.randint(-size, size) for _ in range(size)]
    if kind == "sorted":
        return list(range(size))
    if kind == "reversed":
        return list(range(size, 0, -1))
    if kind == "nearly sorted":
        data = list(range(size))
        for _ in range(size // 10):
            i, j = random.sample(range(size), 2)
            data[i], data[j] = data[j], data[i]
        return data
    raise ValueError(f"Unknown dataset kind:" f"{kind!r}")

ALGORITHMS = dict(SAMUEL_SORTS)
ALGORITHMS["bubble_sort"] = bubble_sort
ALGORITHMS["escatell_quicksort"] = escatell_quicksort

SIZES =(10, 100, 1000, 5000)
KINDS = ("random", "sorted", "reversed", "nearly sorted")

def benchmark_algorithms():
    rows = []
    for kind in KINDS:
        for size in SIZES:
            data = generate_dataset(kind, size)
            for name, algorithm in ALGORITHMS.items():
                result = algorithm(data)
                rows.append({
                    "algorithm": name,
                    "size": size,
                    "dataset": kind,
                    "comparisons": result.comparisons,
                    "swaps": result.swaps if result.swaps is not None else "",
                    "shifts": result.shifts if result.shifts is not None else "",
                    "runtime_sec": result.elapsed_seconds,
                    "correct": result.correct,
                    })
    return rows

def printTable(rows):
    print("{:<16} {:>6} {:>15} {:>12} {:>10} {:>10} {:>14} {:>8}".format(
            "Algorithm", "Size", "Dataset", "Comparisons", "Swaps", "Shifts", "Runtime (sec)", "Correct"
        ))
    print("-" * 100)
    for row in rows:
        swaps = str(row["swaps"]) if row["swaps"] != "" else "none"
        shifts = str(row["shifts"]) if row["shifts"] != "" else "none"
        print(
                "{:<16} {:>6} {:>15} {:>12} {:>10} {:>10} {:>14} {:>8}".format(
                    row["algorithm"],
                    row["size"],
                    row["dataset"],
                    row["comparisons"],
                    swaps,
                    shifts,
                    row["runtime_sec"],
                    "Yes" if row["correct"] else "No"))
            
            

def savecsv(rows, path="benchmark_results.csv"):
    with open(path, "w", newline="") as csvfile:
        fieldnames = [
            "algorithm",
            "size",
            "dataset",
            "comparisons",
            "swaps",
            "shifts",
            "runtime_sec",
            "correct",
        ]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    results = benchmark_algorithms()
    print(results)
    savecsv(results)
    print("Saved benchmark_results.csv")