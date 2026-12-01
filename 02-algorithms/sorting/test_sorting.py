"""Check every sorting algorithm against Python's built-in sorted().

Run from the repo root with either:
    python -m pytest 02-algorithms/sorting
    python 02-algorithms/sorting/test_sorting.py
"""
import random

from bubble_sort import bubble_sort
from counting_sort import counting_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from selection_sort import selection_sort

ALGORITHMS = [bubble_sort, insertion_sort, selection_sort, merge_sort, quick_sort, counting_sort]

EDGE_CASES = [
    [],
    [1],
    [2, 1],
    [3, 3, 3],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0],
]


def cases():
    rng = random.Random(0)
    random_lists = [[rng.randint(-50, 50) for _ in range(rng.randint(0, 40))] for _ in range(50)]
    return EDGE_CASES + random_lists


def test_all_algorithms_match_sorted():
    for sort in ALGORITHMS:
        for case in cases():
            assert sort(list(case)) == sorted(case), f"{sort.__name__} failed on {case}"


if __name__ == "__main__":
    test_all_algorithms_match_sorted()
    print(f"All {len(ALGORITHMS)} algorithms passed.")
