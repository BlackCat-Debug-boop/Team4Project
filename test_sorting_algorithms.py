import unittest

from sorting_algorithms import insertion_sort, merge_sort, selection_sort


class SortingAlgorithmTests(unittest.TestCase):
    def test_algorithms_sort_without_mutating_the_input(self):
        algorithms = (selection_sort, insertion_sort, merge_sort)
        cases = (
            [],
            [7],
            [4, -2, 4, 0, -2],
            [1, 2, 3, 4],
            [5, 4, 3, 2, 1],
        )

        for algorithm in algorithms:
            for case in cases:
                with self.subTest(algorithm=algorithm.__name__, case=case):
                    original = list(case)
                    result = algorithm(original)
                    self.assertEqual(result.values, sorted(case))
                    self.assertTrue(result.correct)
                    self.assertEqual(original, case)

    def test_operation_counters_and_not_applicable_metrics(self):
        selection = selection_sort([3, 1, 2])
        self.assertEqual(selection.comparisons, 3)
        self.assertEqual(selection.swaps, 2)
        self.assertIsNone(selection.shifts)

        insertion = insertion_sort([3, 1, 2])
        self.assertEqual(insertion.comparisons, 3)
        self.assertEqual(insertion.shifts, 2)
        self.assertIsNone(insertion.swaps)

        merge = merge_sort([3, 1, 2])
        self.assertEqual(merge.comparisons, 3)
        self.assertIsNone(merge.swaps)
        self.assertIsNone(merge.shifts)


if __name__ == "__main__":
    unittest.main()
