
# Team 4 — Search and Sorting Toolkit

## CSCE 4110 — Algorithms

### Project: Search and Sorting Toolkit — Algorithm Performance Comparison

**Team Members:**
- DeWayne Waldon
- Samuel Afon
- Nadia Escatell

## Project Overview

The Search and Sorting Toolkit is a Python-based program that demonstrates and compares different searching and sorting algorithms.

The purpose of this project is to show how algorithms perform when processing different datasets. Users can select an algorithm, enter a list of integers, and view the results.

The program measures comparisons, swaps or shifts when applicable, execution time, and correctness.

This allows users to compare practical algorithm performance with the time complexities discussed in CSCE 4110.

## Implemented Algorithms

### Searching Algorithms

**Linear Search**
- Searches the dataset one element at a time.
- Returns the index of the first matching target.
- Counts comparisons and measures execution time.
- Worst-case time complexity: O(n).

**Binary Search**
- Sorts a copy of the dataset before searching.
- Repeatedly divides the search range in half.
- Returns the target's index in the sorted copy.
- Counts search comparisons and measures execution time.
- Search-phase time complexity: O(log n).

### Sorting Algorithms

**Bubble Sort**
- Compares adjacent elements and swaps them when necessary.
- Stops early when a complete pass requires no swaps.
- Tracks comparisons, swaps, execution time, and correctness.
- Worst-case time complexity: O(n²).

**Selection Sort**
- Finds the smallest element in the unsorted section.
- Moves it into the correct position.
- Tracks comparisons, swaps, execution time, and correctness.
- Time complexity: O(n²).

**Insertion Sort**
- Builds a sorted section by inserting elements into their correct positions.
- Tracks comparisons, shifts, execution time, and correctness.
- Worst-case time complexity: O(n²).

**Merge Sort**
- Divides the dataset into smaller sections.
- Recursively sorts and merges those sections.
- Tracks comparisons, execution time, and correctness.
- Time complexity: O(n log n).

**Quick Sort**
- Uses the last element as the pivot.
- Partitions the dataset and recursively sorts the partitions.
- Tracks comparisons, swaps, execution time, and correctness.
- Average time complexity: O(n log n).
- Worst-case time complexity: O(n²).

## Team Responsibilities

### DeWayne Waldon
- Implemented Linear Search.
- Implemented Binary Search.
- Implemented Bubble Sort.
- Created automated tests for these algorithms.
- Assisted with menu integration.
- Responsible for the project introduction, searching algorithm demonstration, and program overview.

### Samuel Afon
- Implemented Selection Sort.
- Implemented Insertion Sort.
- Implemented Merge Sort.
- Developed the main program and menu integration.
- Created sorting algorithm tests.
- Responsible for demonstrating his sorting algorithms and explaining implementation and testing.

### Nadia Escatell
- Implemented Quick Sort.
- Developed dataset generation and benchmarking.
- Added performance comparisons using different dataset sizes and arrangements.
- Responsible for demonstrating Quick Sort, benchmark results, and performance analysis.

## Project Files

```text
Team4-Search-and-Sorting-Toolkit/
│
├── main.py
├── sorting_algorithms.py
├── dewayne_algorithms.py
├── escatell_algorthims.py
├── benmark.py
├── test_sorting_algorithms.py
├── test_dewayne_algorithms.py
├── README.md
└── CSCE 4110_Project_Proposal_Team4.docx
```

**File Descriptions:**

- `main.py` — Main program and interactive menu.
- `sorting_algorithms.py` — Selection Sort, Insertion Sort, and Merge Sort.
- `dewayne_algorithms.py` — Linear Search, Binary Search, and Bubble Sort.
- `escatell_algorthims.py` — Quick Sort.
- `benmark.py` — Dataset generation, benchmarking, and CSV export.
- `test_sorting_algorithms.py` — Tests for Samuel's sorting algorithms.
- `test_dewayne_algorithms.py` — Tests for DeWayne's algorithms.
- `README.md` — Project documentation.

## Requirements

- Python 3.9 or newer.
- Visual Studio Code or another Python-compatible editor.
- Terminal or command line.

The program uses Python standard-library modules. No additional Python packages are required.

## How to Run the Program

1. Download or clone the GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Make sure the terminal is in the directory containing `main.py`.
5. Run:

```bash
python3 main.py
```

The main menu will appear.

## Main Menu

```text
SEARCH AND SORTING TOOLKIT

1. Selection Sort
2. Insertion Sort
3. Merge Sort
4. Bubble Sort
5. Quick Sort
6. Compare all sorting algorithms
7. Linear Search
8. Binary Search
0. Exit
```

Select an option by entering its number.

For sorting algorithms, the user enters comma-separated integers.

For searching algorithms, the user enters a dataset and a target value.

The comparison option runs all registered sorting algorithms using the same original dataset.

## Example: Linear Search

**Dataset:**

```text
38,27,43,3,9,82,10
```

**Target:**

```text
43
```

**Expected Results:**

```text
Algorithm: Linear Search
Target: 43
Searched dataset: [38, 27, 43, 3, 9, 82, 10]
Found: Yes
Index: 2
Comparisons: 3
Result verified: Yes
```

Linear Search checks 38, then 27, then 43.

The target is found after three comparisons at index 2.

Python uses zero-based indexing, so index 2 represents the third element.

The program also displays execution time, which varies between runs.

## Example: Bubble Sort

**Dataset:**

```text
5,1,4,2,8
```

**Expected Sorted Output:**

```text
[1, 2, 4, 5, 8]
```

**Expected Measurements:**

```text
Algorithm: Bubble Sort
Comparisons: 9
Swaps: 4
Shifts: N/A
Sorted correctly: Yes
```

The program also reports execution time.

## Algorithm Result Formats

### Sorting Results

Sorting functions return a shared `SortResult` object from `sorting_algorithms.py`.

Fields include:

- `algorithm` — Algorithm name.
- `values` — Sorted dataset.
- `comparisons` — Number of comparisons.
- `swaps` — Number of swaps, when applicable.
- `shifts` — Number of shifts, when applicable.
- `elapsed_seconds` — Execution time.
- `correct` — Whether the output matches the expected sorted result.

Each sorting algorithm processes a copy of the original dataset.

Python's built-in `sorted()` is used for correctness verification, not as the implementation of the sorting algorithms.

### Searching Results

Searching functions return a `SearchResult` object from `dewayne_algorithms.py`.

Fields include:

- `algorithm` — Algorithm name.
- `values` — Dataset searched.
- `target` — Value being searched for.
- `index` — Position where the target was found.
- `comparisons` — Number of comparisons.
- `elapsed_seconds` — Execution time.
- `found` — Whether the target was found.
- `correct` — Whether the result is verified.
- `sorted_for_search` — Whether a sorted copy was used.

Linear Search uses the original dataset order.

Binary Search sorts a copy of the input before searching. Its reported index refers to that sorted copy.

For Binary Search, the comparison count covers the search phase, while the measured runtime includes preparation of the sorted copy.

## Dataset Generation and Benchmarking

The benchmarking module generates datasets in four arrangements:

1. Random
2. Already sorted
3. Reverse sorted
4. Nearly sorted

Dataset sizes include:

- 10 elements
- 100 elements
- 1,000 elements
- 5,000 elements

These datasets allow the team to compare how algorithm performance changes with input size and arrangement.

### Run the Benchmark

Open the terminal in the project directory and enter:

```bash
python3 benmark.py
```

The benchmark runs all five sorting algorithms on each dataset type and size.

This produces 80 benchmark results.

The program prints a performance table and saves the results in:

```text
benchmark_results.csv
```

The CSV file contains:

- Algorithm name
- Dataset size
- Dataset arrangement
- Comparisons
- Swaps
- Shifts
- Runtime in seconds
- Correctness result

Benchmark runtimes depend on the computer and execution environment.

## Testing

The project includes automated tests to verify algorithm correctness and operation counting.

Tests cover:

- Empty datasets
- Single-element datasets
- Already sorted data
- Reverse-sorted data
- Duplicate values
- Negative integers
- Successful searches
- Missing targets
- Comparison and swap counts
- Input validation
- Original dataset preservation

### Run All Automated Tests

From the project directory, enter:

```bash
python3 -m unittest discover -v
```

The terminal will display the test results.

Successful tests should report:

```text
OK
```

### Run DeWayne's Tests

```bash
python3 -m unittest test_dewayne_algorithms -v
```

### Run Samuel's Tests

```bash
python3 -m unittest test_sorting_algorithms -v
```

## Performance Comparison

The program compares algorithms using the same input data.

The results include:

- Comparisons performed
- Swaps or shifts
- Execution time
- Correctness

Expected time complexities:

| Algorithm | Average Time | Worst Time |
|-----------|--------------|------------|
| Linear Search | O(n) | O(n) |
| Binary Search (search phase) | O(log n) | O(log n) |
| Bubble Sort | O(n²) | O(n²) |
| Selection Sort | O(n²) | O(n²) |
| Insertion Sort | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n²) |

Actual execution times may differ because of system performance, dataset arrangement, and input size.

The goal is to observe performance patterns and relate them to algorithm theory.

## Project Demonstration

The final video presentation is divided among the three team members.

**DeWayne Waldon**
- Introduces the project.
- Explains its purpose and the main program flow.
- Demonstrates Linear Search.

**Samuel Afon**
- Demonstrates Selection Sort, Insertion Sort, and Merge Sort.
- Explains implementation and testing.

**Nadia Escatell**
- Demonstrates Quick Sort.
- Explains dataset generation, benchmarking, and performance comparisons.

## Conclusion

The Search and Sorting Toolkit demonstrates how searching and sorting algorithms operate and how their performance changes with different datasets.

By measuring comparisons, swaps, shifts, execution time, and correctness, the program connects algorithm theory with practical execution.

The project also demonstrates teamwork through separate Python modules, shared result formats, automated testing, and integration into a single menu-driven application.

## References

- Python Documentation: https://docs.python.org/3/
- Python unittest Documentation: https://docs.python.org/3/library/unittest.html
- Python time Documentation: https://docs.python.org/3/library/time.html
- University of North Texas — CSCE 4110 Algorithms course materials.
