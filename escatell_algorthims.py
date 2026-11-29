#Had claud ai help me edit and assist me with the orginal code I had created.
from time import perf_counter
from typing import Sequence

from sorting_algorithms import SortResult

def escatell_quicksort(items: Sequence[int]) -> SortResult:
    arrays = list(items)
    if any(type(arr)is not int for arr in arrays):
        raise ValueError("All items will only contain integers.")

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
        if low < high:
            p = partition(low, high)
            quick_range(low, p - 1)
            quick_range(p + 1, high)

    quick_range(0, len(arrays) - 1)
    elapsed = perf_counter() - beginning
    return SortResult(
        algorithms="Quick Sort",
        arrays=arrays,
        comparisons=comparisons,
        swamps=swaps,
        shifts=None,
        elapsed_seconds=elapsed,
        correct= arrays == sorted(arrays),
    )