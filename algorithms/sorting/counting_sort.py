"""Counting sort

Works for whole numbers only. Instead of comparing items, count how many
times each value appears, then write the values back out in order.
Negative numbers work too: we shift every value by the minimum first.

Time:  O(n + k), where k is the range of values (max - min + 1)
Space: O(n + k)
Best when the range of values is small compared to the number of items.
"""


def counting_sort(items: list[int]) -> list[int]:
    if not items:
        return []

    smallest, biggest = min(items), max(items)
    counts = [0] * (biggest - smallest + 1)
    for x in items:
        counts[x - smallest] += 1

    result = []
    for offset, count in enumerate(counts):
        result.extend([offset + smallest] * count)
    return result


if __name__ == "__main__":
    print(counting_sort([-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0]))
