import time

def nested_loop(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

for n in [100, 500, 1000]:
    start = time.perf_counter()
    result = nested_loop(n)
    end = time.perf_counter()

    print("Data Size:", n)
    print("Total Operations:", result)
    print("Execution Time:", (end - start) * 1000, "milliseconds")
    print()