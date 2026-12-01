# Sorting Algorithms

Sorting is the classic first topic in algorithms. Every algorithm below solves the same problem in a different way, which makes it the best place to learn how to compare algorithms by **time** and **space** (Big-O).

## Learn them in this order

| # | Algorithm | File | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|---|---|
| 1 | Bubble sort | [bubble_sort.py](bubble_sort.py) | O(n) | O(n²) | O(n²) | O(1) | Yes |
| 2 | Selection sort | [selection_sort.py](selection_sort.py) | O(n²) | O(n²) | O(n²) | O(1) | No |
| 3 | Insertion sort | [insertion_sort.py](insertion_sort.py) | O(n) | O(n²) | O(n²) | O(1) | Yes |
| 4 | Merge sort | [merge_sort.py](merge_sort.py) | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| 5 | Quick sort | [quick_sort.py](quick_sort.py) | O(n log n) | O(n log n) | O(n²) | O(n)* | Yes* |
| 6 | Counting sort | [counting_sort.py](counting_sort.py) | O(n + k) | O(n + k) | O(n + k) | O(n + k) | — |

\* For the simple version in this folder. The classic in-place quick sort uses O(log n) extra space and is not stable.
`k` is the range of values (max − min + 1). Counting sort only works on whole numbers.

**Stable** means equal items keep their original order. It matters when you sort records, such as sorting students by grade while keeping them in alphabetical order within each grade.

## Key ideas

- **1–3 are simple and O(n²).** They're fine for small lists and teach you loops, swaps and in-place updates.
- **4–5 use divide and conquer.** Split the problem, solve the halves with recursion, then combine. This idea comes back again and again.
- **6 doesn't compare items at all.** That's how it beats O(n log n), the lower limit for comparison-based sorts.
- **In real code, use `sorted()` or `list.sort()`.** Python uses Timsort, a mix of merge sort and insertion sort.

## Run and test

```bash
python 02-algorithms/sorting/merge_sort.py      # run one algorithm on an example list
python 02-algorithms/sorting/test_sorting.py    # check all of them against sorted()
```

## Try it yourself

1. Count the swaps bubble sort makes on a sorted list, then on a reversed list.
2. Change quick sort to use the middle item as the pivot. Does it still hit O(n²) on sorted input?
3. Time `merge_sort` and `insertion_sort` on 10, 1,000 and 10,000 items. Where does the O(n²) one become too slow?
