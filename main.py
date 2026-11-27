"""Menu-driven integration point for the team's sorting algorithms."""

from typing import Sequence

from sorting_algorithms import SAMUEL_SORTS, SortFunction, SortResult

from dewayne_algorithms import (
    linear_search,
    binary_search,
    bubble_sort,
    SearchResult,
)


SORT_ALGORITHMS: dict[str, SortFunction] = dict(SAMUEL_SORTS)


def register_sort_algorithm(name: str, algorithm: SortFunction) -> None:
    """Add or replace an algorithm in the individual-run and comparison menus."""
    if not name.strip():
        raise ValueError("Algorithm name cannot be empty.")
    SORT_ALGORITHMS[name] = algorithm

register_sort_algorithm("Bubble Sort", bubble_sort)


def _read_dataset() -> list[int]:
    while True:
        raw = input("Enter integers separated by commas (e.g. 8, 3, 5): ").strip()
        try:
            if not raw:
                return []
            return [int(value.strip()) for value in raw.split(",")]
        except ValueError:
            print("Please enter whole numbers separated by commas.")


def _display_result(result: SortResult) -> None:
    print("\nAlgorithm:", result.algorithm)
    print("Sorted:", result.values)
    print("Comparisons:", result.comparisons)
    print("Swaps:", result.swaps if result.swaps is not None else "N/A")
    print("Shifts:", result.shifts if result.shifts is not None else "N/A")
    print("Runtime: {:.6f} seconds".format(result.elapsed_seconds))
    print("Sorted correctly:", "Yes" if result.correct else "No")


def _display_comparison(results: Sequence[SortResult]) -> None:
    print("\n{:<20} {:>12} {:>10} {:>10} {:>16} {:>10}".format(
        "Algorithm", "Comparisons", "Swaps", "Shifts", "Runtime (sec)", "Correct"
    ))
    for result in results:
        swaps = str(result.swaps) if result.swaps is not None else "N/A"
        shifts = str(result.shifts) if result.shifts is not None else "N/A"
        print("{:<20} {:>12} {:>10} {:>10} {:>16.6f} {:>10}".format(
            result.algorithm,
            result.comparisons,
            swaps,
            shifts,
            result.elapsed_seconds,
            "Yes" if result.correct else "No",
        ))


def run_menu() -> None:
    while True:
        names = list(SORT_ALGORITHMS)
        print("\nSEARCH AND SORTING TOOLKIT")
        for index, name in enumerate(names, start=1):
            print("{}. {}".format(index, name))
        compare_option = len(names) + 1
        print("{}. Compare all sorting algorithms".format(compare_option))
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye.")
            return

        try:
            option = int(choice)
        except ValueError:
            print("Please choose one of the listed options.")
            continue

        if 1 <= option <= len(names):
            name = names[option - 1]
            dataset = _read_dataset()
            print("Original:", dataset)
            _display_result(SORT_ALGORITHMS[name](dataset))
        elif option == compare_option:
            dataset = _read_dataset()
            print("Original:", dataset)
            results = [
                algorithm(dataset) for algorithm in SORT_ALGORITHMS.values()
            ]
            _display_comparison(results)
        else:
            print("Please choose one of the listed options.")


if __name__ == "__main__":
    run_menu()
