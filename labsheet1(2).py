import time

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

for n in [10000, 50000, 100000]:
    arr = list(range(n))
    target = n - 1

    start = time.perf_counter()
    linear_search(arr, target)
    linear_time = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    binary_search(arr, target)
    binary_time = (time.perf_counter() - start) * 1000

    print("Array Size:", n)
    print("Linear Search:", linear_time, "ms")
    print("Binary Search:", binary_time, "ms")
    print()