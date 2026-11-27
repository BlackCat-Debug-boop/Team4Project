"""Tests for DeWayne's search methods and Bubble Sort.

Run: python3 -m unittest test_dewayne_algorithms.py -v
"""

import unittest

from dewayne_algorithms import binary_search, bubble_sort, linear_search
from sorting_algorithms import SortResult


class DeWayneAlgorithmTests(unittest.TestCase):
    def test_linear_search_beginning_middle_end_and_missing(self):
        data = [14, 8, 3, 19, 2]
        for target, index, comparisons in [
            (14, 0, 1), (3, 2, 3), (2, 4, 5), (50, -1, 5)
        ]:
            with self.subTest(target=target):
                result = linear_search(data, target)
                self.assertEqual(result.index, index)
                self.assertEqual(result.comparisons, comparisons)
                self.assertEqual(result.found, index != -1)
                self.assertTrue(result.correct)
                self.assertEqual(result.values, data)

    def test_linear_search_empty_and_duplicates(self):
        self.assertEqual(linear_search([], 10).index, -1)
        self.assertEqual(linear_search([], 10).comparisons, 0)
        self.assertEqual(linear_search([4, 9, 4, 7], 4).index, 0)

    def test_binary_search_sorts_copy_without_changing_original(self):
        data = [13, 5, 9, 1, 7]
        before = data.copy()
        result = binary_search(data, 9)
        self.assertEqual(data, before)
        self.assertEqual(result.values, [1, 5, 7, 9, 13])
        self.assertEqual(result.index, 3)
        self.assertTrue(result.found and result.correct)
        self.assertTrue(result.sorted_for_search)
        self.assertLessEqual(result.comparisons, 3)

    def test_binary_search_first_duplicate_and_not_found(self):
        found = binary_search([4, 1, 4, 2], 4)
        self.assertEqual(found.values, [1, 2, 4, 4])
        self.assertEqual(found.index, 2)
        self.assertTrue(found.correct)
        missing = binary_search([3, 7, 1, 5], 20)
        self.assertEqual(missing.index, -1)
        self.assertFalse(missing.found)
        self.assertTrue(missing.correct)
        self.assertEqual(binary_search([], 9).comparisons, 0)

    def test_bubble_sort_correctness_and_unchanged_input(self):
        cases = ([], [10], [4, -2, 4, 0, -2], [1, 2, 3, 4], [5, 4, 3, 2, 1])
        for case in cases:
            with self.subTest(case=case):
                before = case.copy()
                result = bubble_sort(case)
                self.assertIsInstance(result, SortResult)
                self.assertEqual(result.values, sorted(case))
                self.assertTrue(result.correct)
                self.assertEqual(case, before)
                self.assertIsNone(result.shifts)

    def test_bubble_sort_counts_and_early_termination(self):
        result = bubble_sort([3, 1, 2])
        self.assertEqual(result.comparisons, 3)
        self.assertEqual(result.swaps, 2)
        ordered = bubble_sort([1, 2, 3, 4, 5])
        self.assertEqual(ordered.comparisons, 4)
        self.assertEqual(ordered.swaps, 0)
        reversed_result = bubble_sort([4, 3, 2, 1])
        self.assertEqual(reversed_result.comparisons, 6)
        self.assertEqual(reversed_result.swaps, 6)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            linear_search([1, "2"], 2)
        with self.assertRaises(ValueError):
            binary_search([1, 2], "2")
        with self.assertRaises(ValueError):
            bubble_sort([3, 2.5, 1])


if __name__ == "__main__":
    unittest.main()
