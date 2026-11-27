"""Sorting algorithms implemented for Samuel Afon's project module."""

from dataclasses import dataclass
from time import perf_counter
from typing import Callable, Optional, Sequence


@dataclass(frozen=True)
class SortResult:
    """Sorted output and comparable operation counts for one algorithm."""

    algorithm: str
    values: list[int]
    comparisons: int
    swaps: Optional[int]
    shifts: Optional[int]
    elapsed_seconds: float
    correct: bool


SortFunction = Callable[[Sequence[int]], SortResult]


def _make_result(
    algorithm: str,
    original: Sequence[int],
    values: list[int],
    comparisons: int,
    swaps: Optional[int],
    shifts: Optional[int],
    started_at: float,
) -> SortResult:
    elapsed_seconds = perf_counter() - started_at
    return SortResult(
        algorithm=algorithm,
        values=values,
        comparisons=comparisons,
        swaps=swaps,
        shifts=shifts,
        elapsed_seconds=elapsed_seconds,
        correct=values == sorted(original),
    )


def selection_sort(items: Sequence[int]) -> SortResult:
    """Sort a copy of items with Selection Sort and count comparisons/swaps."""
    values = list(items)
    comparisons = 0
    swaps = 0
    started_at = perf_counter()

    for boundary in range(len(values) - 1):
        minimum = boundary
        for index in range(boundary + 1, len(values)):
            comparisons += 1
            if values[index] < values[minimum]:
                minimum = index

        if minimum != boundary:
            values[boundary], values[minimum] = values[minimum], values[boundary]
            swaps += 1

    return _make_result(
        "Selection Sort", items, values, comparisons, swaps, None, started_at
    )


def insertion_sort(items: Sequence[int]) -> SortResult:
    """Sort a copy of items with Insertion Sort and count comparisons/shifts."""
    values = list(items)
    comparisons = 0
    shifts = 0
    started_at = perf_counter()

    for index in range(1, len(values)):
        current = values[index]
        position = index
        while position > 0:
            comparisons += 1
            if values[position - 1] <= current:
                break
            values[position] = values[position - 1]
            shifts += 1
            position -= 1
        values[position] = current

    return _make_result(
        "Insertion Sort", items, values, comparisons, None, shifts, started_at
    )


def merge_sort(items: Sequence[int]) -> SortResult:
    """Sort a copy of items with Merge Sort and count merge comparisons."""
    values = list(items)
    comparisons = 0
    started_at = perf_counter()

    def sort_range(start: int, end: int) -> None:
        nonlocal comparisons
        if end - start < 2:
            return

        middle = (start + end) // 2
        sort_range(start, middle)
        sort_range(middle, end)

        left = values[start:middle]
        right = values[middle:end]
        left_index = 0
        right_index = 0
        output_index = start

        while left_index < len(left) and right_index < len(right):
            comparisons += 1
            if left[left_index] <= right[right_index]:
                values[output_index] = left[left_index]
                left_index += 1
            else:
                values[output_index] = right[right_index]
                right_index += 1
            output_index += 1

        while left_index < len(left):
            values[output_index] = left[left_index]
            left_index += 1
            output_index += 1

        while right_index < len(right):
            values[output_index] = right[right_index]
            right_index += 1
            output_index += 1

    sort_range(0, len(values))
    return _make_result(
        "Merge Sort", items, values, comparisons, None, None, started_at
    )


SAMUEL_SORTS: dict[str, SortFunction] = {
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
}
