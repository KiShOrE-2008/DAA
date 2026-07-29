import random
import time
import sys

sys.setrecursionlimit(20000)

comparisons = 0


def partition(arr, low, high):
    global comparisons

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        comparisons += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def deterministic_quicksort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        deterministic_quicksort(arr, low, p - 1)
        deterministic_quicksort(arr, p + 1, high)


def randomized_quicksort(arr, low, high):
    if low < high:
        r = random.randint(low, high)
        arr[r], arr[high] = arr[high], arr[r]

        p = partition(arr, low, high)

        randomized_quicksort(arr, low, p - 1)
        randomized_quicksort(arr, p + 1, high)


def run(name, func, arr):
    global comparisons

    data = arr[:]
    comparisons = 0

    start = time.perf_counter()

    func(data, 0, len(data) - 1)

    end = time.perf_counter()

    print(
        f"{name:<15} Comparisons = {comparisons:<10} Time = {(end-start)*1000:.2f} ms"
    )


N = 5000

random_array = [random.randint(1, 100000) for _ in range(N)]
sorted_array = list(range(N))
reverse_array = list(range(N, 0, -1))

print("\nRandom Input")
run("Deterministic", deterministic_quicksort, random_array)
run("Randomized", randomized_quicksort, random_array)

print("\nSorted Input")
run("Deterministic", deterministic_quicksort, sorted_array)
run("Randomized", randomized_quicksort, sorted_array)

print("\nReverse Input")
run("Deterministic", deterministic_quicksort, reverse_array)
run("Randomized", randomized_quicksort, reverse_array)