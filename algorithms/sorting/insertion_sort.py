"""Insertion sort

Split the list into a sorted part (left) and an unsorted part (right).
Take the next item from the unsorted part and slide it left until it sits in
the right place, like sorting playing cards in your hand.

Time:  O(n^2), or O(n) when the list is already sorted
Space: O(1), sorts the list in place
"""


def insertion_sort(items: list) -> list:
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]  # shift bigger items one step right
            j -= 1
        items[j + 1] = key
    return items


if __name__ == "__main__":
    print(insertion_sort([-9, 1, 9, 4, 6, -10, 9, 5, 6, 7, 3, 2, 1, 0]))
