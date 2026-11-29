#had to ask claud ai, to show me and assist on how to create a table and the most efficeint way to generate dataset.


import csv
import random

from sorting_algorithms import SAMUEL_SORTS
from dewayne_algorithms import bubble_sort
from escatell_algorthims import escatell_quicksort


def generate_dataset(kind, size, seed=4110):
    rng = random.Random(seed)

    if size < 0:
        raise ValueError("Size must be nonnegative")

    if kind == "random":
        return [rng.randint(-size, size) for _ in range(size)]

    if kind == "sorted":
        return list(range(size))

    if kind == "reversed":
        return list(range(size, 0, -1))

    if kind == "nearly sorted":
        data = list(range(size))

        for _ in range(size // 10):
            i, j = rng.sample(range(size), 2)
            data[i], data[j] = data[j], data[i]

        return data

    raise ValueError(f"Unknown dataset kind: {kind!r}")


ALGORITHMS = dict(SAMUEL_SORTS)
ALGORITHMS["Bubble Sort"] = bubble_sort
ALGORITHMS["Quick Sort"] = escatell_quicksort

SIZES = (10, 100, 1000, 5000)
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
    print(
        "{:<20} {:>6} {:>15} {:>12} {:>10} {:>10} {:>14} {:>8}".format(
            "Algorithm",
            "Size",
            "Dataset",
            "Comparisons",
            "Swaps",
            "Shifts",
            "Runtime (sec)",
            "Correct",
        )
    )

    print("-" * 105)

    for row in rows:
        swaps = str(row["swaps"]) if row["swaps"] != "" else "none"
        shifts = str(row["shifts"]) if row["shifts"] != "" else "none"

        print(
            "{:<20} {:>6} {:>15} {:>12} {:>10} {:>10} {:>14.6f} {:>8}".format(
                row["algorithm"],
                row["size"],
                row["dataset"],
                row["comparisons"],
                swaps,
                shifts,
                row["runtime_sec"],
                "Yes" if row["correct"] else "No",
            )
        )


def savecsv(rows, path="benchmark_results.csv"):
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

    with open(path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    results = benchmark_algorithms()
    printTable(results)
    savecsv(results)
    print("Saved benchmark_results.csv")
