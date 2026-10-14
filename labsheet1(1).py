import time

def linear_search(data, key):
    for i in range(len(data)):
        if data[i] == key:
            return i
    return -1

n = 100000
data = list(range(n))
key = 99999

start = time.perf_counter()
result = linear_search(data, key)
end = time.perf_counter()

print("Array Size:", n)
print("Target Found at Index:", result)
print("Execution Time:", (end - start) * 1000, "milliseconds")