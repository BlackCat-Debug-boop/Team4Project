"""DeWayne Waldon - CSCE 4110 Team 4 project contribution.

Implements Linear Search, Binary Search, and Bubble Sort.
Bubble Sort uses Samuel's existing SortResult so it works in his menu.
"""

from dataclasses import dataclass
from time import perf_counter
from typing import Sequence

from sorting_algorithms import SortResult


@dataclass(frozen=True)
class SearchResult:
    """Result from searching a dataset for one integer target.

    `index` refers to `values` (the actual searched data). Binary Search
    searches a sorted copy; Linear Search searches the original order.
    """

    algorithm: str
    values: list[int]
    target: int
    index: int
    comparisons: int
    elapsed_seconds: float
    found: bool
    correct: bool
    sorted_for_search: bool


def _validated_input(items: Sequence[int], target: int) -> list[int]:
    """Reject non-integer values rather than silently searching invalid data."""
    values = list(items)
    if type(target) is not int or any(type(value) is not int for value in values):
        raise ValueError("The dataset and target must contain only integers.")
    return values


def _search_result(
    name: str,
    values: list[int],
    target: int,
    index: int,
    comparisons: int,
    elapsed: float,
    sorted_for_search: bool,
) -> SearchResult:
    # The Python .index() check is for correctness verification only.
    expected_index = values.index(target) if target in values else -1
    return SearchResult(
        algorithm=name,
        values=values,
        target=target,
        index=index,
        comparisons=comparisons,
        elapsed_seconds=elapsed,
        found=index != -1,
        correct=index == expected_index,
        sorted_for_search=sorted_for_search,
    )


def linear_search(items: Sequence[int], target: int) -> SearchResult:
    """Look at each value in original order; O(n) worst-case time.

    A comparison means one dataset element inspected against the target.
    Returns the first matching position, or -1 when absent.
    """
    values = _validated_input(items, target)
    comparisons = 0
    found_index = -1
    start = perf_counter()

    for index, value in enumerate(values):
        comparisons += 1
        if value == target:
            found_index = index
            break

    elapsed = perf_counter() - start
    return _search_result(
        "Linear Search", values, target, found_index, comparisons, elapsed, False
    )


def binary_search(items: Sequence[int], target: int) -> SearchResult:
    """Sort a COPY and binary-search it; O(log n) for the search phase.

    Sorting the copy is preparatory work and is INCLUDED in runtime, but its
    comparisons are NOT counted in the binary-search comparison counter.
    Returns the first matching index in the SORTED dataset, not the original.
    """
    original = _validated_input(items, target)
    start = perf_counter()
    values = sorted(original)
    left, right = 0, len(values) - 1
    comparisons = 0
    found_index = -1

    while left <= right:
        middle = (left + right) // 2
        comparisons += 1
        if values[middle] == target:
            found_index = middle
            right = middle - 1  # Keep looking left for the first duplicate.
        elif values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    elapsed = perf_counter() - start
    return _search_result(
        "Binary Search", values, target, found_index, comparisons, elapsed, True
    )


def bubble_sort(items: Sequence[int]) -> SortResult:
    """Bubble Sort with early termination; O(n) best, O(n^2) worst.

    Counts each adjacent data comparison and each actual exchange. Sorting
    happens on a copy, and shifts do not apply to Bubble Sort.
    """
    values = list(items)
    if any(type(value) is not int for value in values):
        raise ValueError("The dataset must contain only integers.")

    comparisons = 0
    swaps = 0
    start = perf_counter()

    for pass_number in range(len(values) - 1):
        swapped = False
        for index in range(len(values) - pass_number - 1):
            comparisons += 1
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swaps += 1
                swapped = True
        if not swapped:
            break  # Already sorted, so no need to do more passes.

    elapsed = perf_counter() - start
    return SortResult(
        algorithm="Bubble Sort",
        values=values,
        comparisons=comparisons,
        swaps=swaps,
        shifts=None,
        elapsed_seconds=elapsed,
        correct=values == sorted(items),  # For validation only.
    )
