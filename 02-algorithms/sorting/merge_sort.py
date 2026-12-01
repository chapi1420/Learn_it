"""Merge sort

Divide and conquer: split the list in half, sort each half with recursion,
then merge the two sorted halves into one sorted list.

Time:  O(n log n) in every case
Space: O(n) for the merged lists (an in-place version exists, but it is much
       more complicated)
"""


def merge_sort(items: list) -> list:
    if len(items) <= 1:
        return items

    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])

    merged = []
    l = r = 0
    while l < len(left) and r < len(right):
        # "<=" keeps equal items in their original order (a stable sort)
        if left[l] <= right[r]:
            merged.append(left[l])
            l += 1
        else:
            merged.append(right[r])
            r += 1

    # one side is used up; whatever is left on the other side is already sorted
    merged.extend(left[l:])
    merged.extend(right[r:])
    return merged


if __name__ == "__main__":
    print(merge_sort([-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0]))
