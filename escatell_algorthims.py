
# Had claude ai assist me in editing my original code.

from time import perf_counter
from typing import Sequence

from sorting_algorithms import SortResult


def escatell_quicksort(items: Sequence[int]) -> SortResult:
    arrays = list(items)

    if any(type(value) is not int for value in arrays):
        raise ValueError("All items must be integers.")

    comparisons = 0
    swaps = 0
    beginning = perf_counter()

    def partition(low, high):
        nonlocal comparisons, swaps

        pivot = arrays[high]
        i = low - 1

        for j in range(low, high):
            comparisons += 1

            if arrays[j] <= pivot:
                i += 1

                if i != j:
                    arrays[i], arrays[j] = arrays[j], arrays[i]
                    swaps += 1

        if i + 1 != high:
            arrays[i + 1], arrays[high] = arrays[high], arrays[i + 1]
            swaps += 1

        return i + 1

    def quick_range(low, high):
        # Recurse on the smaller side to avoid deep recursion.
        while low < high:
            p = partition(low, high)

            if p - low < high - p:
                quick_range(low, p - 1)
                low = p + 1
            else:
                quick_range(p + 1, high)
                high = p - 1

    quick_range(0, len(arrays) - 1)

    elapsed = perf_counter() - beginning

    return SortResult(
        algorithm="Quick Sort",
        values=arrays,
        comparisons=comparisons,
        swaps=swaps,
        shifts=None,
        elapsed_seconds=elapsed,
        correct=arrays == sorted(items),
    )
