"""Quick sort

Divide and conquer: pick a pivot (here, the last item), put everything smaller
or equal on its left and everything bigger on its right, then sort both sides
with recursion.

Time:  O(n log n) on average, O(n^2) in the worst case (for example, an
       already sorted list, because the last item is then always the biggest)
Space: O(n), because this simple version builds new lists. The classic
       in-place version (Lomuto or Hoare partition) needs only O(log n).
"""


def quick_sort(items: list) -> list:
    if len(items) <= 1:
        return items

    pivot = items[-1]
    left = [x for x in items[:-1] if x <= pivot]
    right = [x for x in items[:-1] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


if __name__ == "__main__":
    print(quick_sort([-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0]))
