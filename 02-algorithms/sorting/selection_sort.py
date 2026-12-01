"""Selection sort

Find the smallest item in the unsorted part of the list and swap it into the
first unsorted position. Repeat for the rest of the list.

Time:  O(n^2) in every case
Space: O(1), sorts the list in place
"""


def selection_sort(items: list) -> list:
    n = len(items)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items


if __name__ == "__main__":
    print(selection_sort([-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0]))
