"""Bubble sort

Compare each pair of neighbours and swap them if they are in the wrong order.
After every pass, the biggest remaining number has "bubbled" to the right end.
If a full pass makes no swaps, the list is sorted and we can stop early.

Time:  O(n^2), or O(n) when the list is already sorted
Space: O(1), sorts the list in place
"""


def bubble_sort(items: list) -> list:
    n = len(items)
    swapped = True
    while swapped:
        swapped = False
        for i in range(1, n):
            if items[i - 1] > items[i]:
                items[i - 1], items[i] = items[i], items[i - 1]
                swapped = True
        n -= 1  # the last item of this pass is now in its final place
    return items


if __name__ == "__main__":
    print(bubble_sort([-5, -9, 1, 5, 6, -5, -7, 10, 2, 3, 8]))
