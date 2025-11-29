import random


class Counter:
    def __init__(self):
        self.ops = 0

    def compare(self):
        self.ops += 1

    def assign(self, n=1):
        self.ops += n

    def swap(self):
        self.ops += 1

## ----------------------------------------------------------------------------------------------------------------------------------

def insertion_sort(arr):
    c = Counter()
    a = arr[:]  # copy input
    c.assign(len(a))  # cost of copying

    for i in range(1, len(a)):
        key = a[i]
        c.assign()
        j = i - 1

        while j >= 0:
            c.compare()         # while comparison
            c.compare()         # compare a[j] > key
            if a[j] > key:
                a[j + 1] = a[j]
                c.assign()
                j -= 1
                c.assign()
            else:
                break

        a[j + 1] = key
        c.assign()

    return a, c.ops

## ----------------------------------------------------------------------------------------------------------------------------------

def selection_sort(arr):
    c = Counter()
    a = arr[:]
    c.assign(len(a))

    n = len(a)

    for i in range(n):
        min_index = i
        c.assign()

        for j in range(i + 1, n):
            c.compare()
            if a[j] < a[min_index]:
                min_index = j
                c.assign()

        if min_index != i:
            a[i], a[min_index] = a[min_index], a[i]
            c.swap()

    return a, c.ops

## ----------------------------------------------------------------------------------------------------------------------------------

def shell_sort(arr):
    c = Counter()
    a = arr[:]
    c.assign(len(a))

    n = len(a)
    gap = n // 2

    while gap > 0:
        c.compare()
        for i in range(gap, n):
            temp = a[i]
            c.assign()
            j = i

            while j >= gap:
                c.compare()
                c.compare()
                if a[j - gap] > temp:
                    a[j] = a[j - gap]
                    c.assign()
                    j -= gap
                    c.assign()
                else:
                    break

            a[j] = temp
            c.assign()

        gap //= 2
        c.assign()

    return a, c.ops

## ----------------------------------------------------------------------------------------------------------------------------------

def heapify(a, n, i, c):
    largest = i
    c.assign()

    left = 2 * i + 1
    right = 2 * i + 2
    c.assign(2)

    if left < n:
        c.compare()
        c.compare()
        if a[left] > a[largest]:
            largest = left
            c.assign()

    if right < n:
        c.compare()
        c.compare()
        if a[right] > a[largest]:
            largest = right
            c.assign()

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        c.swap()
        heapify(a, n, largest, c)


def heapsort(arr):
    c = Counter()
    a = arr[:]
    c.assign(len(a))

    n = len(a)

    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i, c)

    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        c.swap()
        heapify(a, i, 0, c)

    return a, c.ops

## ----------------------------------------------------------------------------------------------------------------------------------

def merge(left, right, c):
    merged = []
    c.assign()

    i = j = 0
    c.assign(2)

    while i < len(left) and j < len(right):
        c.compare()
        c.compare()
        if left[i] <= right[j]:
            merged.append(left[i])
            c.assign()
            i += 1
            c.assign()
        else:
            merged.append(right[j])
            c.assign()
            j += 1
            c.assign()

    while i < len(left):
        c.compare()
        merged.append(left[i])
        c.assign()
        i += 1
        c.assign()

    while j < len(right):
        c.compare()
        merged.append(right[j])
        c.assign()
        j += 1
        c.assign()

    return merged


def mergesort(arr, c=None):
    standalone = False
    if c is None:
        c = Counter()
        standalone = True

    a = arr[:]
    c.assign(len(a))

    if len(a) <= 1:
        return a, c.ops if standalone else a

    mid = len(a) // 2
    c.assign()

    left = mergesort(a[:mid], c)
    if isinstance(left, tuple): left = left[0]

    right = mergesort(a[mid:], c)
    if isinstance(right, tuple): right = right[0]

    merged = merge(left, right, c)

    return (merged, c.ops) if standalone else merged

## ----------------------------------------------------------------------------------------------------------------------------------

def partition(a, low, high, c):
    pivot = a[high]
    c.assign()
    i = low - 1
    c.assign()

    for j in range(low, high):
        c.compare()
        c.compare()
        if a[j] <= pivot:
            i += 1
            c.assign()
            a[i], a[j] = a[j], a[i]
            c.swap()

    a[i + 1], a[high] = a[high], a[i + 1]
    c.swap()

    return i + 1


def quicksort_recursive(a, low, high, c):
    if low < high:
        c.compare()
        pi = partition(a, low, high, c)
        quicksort_recursive(a, low, pi - 1, c)
        quicksort_recursive(a, pi + 1, high, c)


def quicksort(arr):
    c = Counter()
    a = arr[:]
    c.assign(len(a))
    quicksort_recursive(a, 0, len(a) - 1, c)
    return a, c.ops


## ----------------------------------------------------------------------------------------------------------------------------------

## gen arr shono

def generate_sorted_list(n):
    """Return a fully sorted list of n integers."""
    return list(range(n))


def generate_random_list(n):
    """Return a fully randomized list of n integers."""
    arr = list(range(n))
    random.shuffle(arr)
    return arr


def generate_partially_sorted_list(n, percent_sorted=50):
    """
    Return a partially sorted list of n integers.
    percent_sorted = percentage of the prefix that is sorted.
    Example: percent_sorted=50 → first half sorted, second half random.
    """
    split = int(n * (percent_sorted / 100))

    # First part: sorted
    first = list(range(split))

    # Second part: random values
    second = list(range(split, n))
    random.shuffle(second)

    return first + second


num_Of_Elements = 1000

for i in range(50):
    lis = generate_random_list(num_Of_Elements)
    sorted_list, operations = quicksort(lis)
    print(operations)

