import random
import time

SIZES = [500, 1_000, 2_000, 4_000]


def intersection_quadratic(first, second):
    result = []
    for a in first:
        for b in second:
            if a == b:
                result.append(a)
                break
    return result


def intersection_linear(first, second):
    seen = set(second)
    return [a for a in first if a in seen]


def measure(function, first, second):
    start = time.perf_counter()
    result = function(first, second)
    return time.perf_counter() - start, result


assert intersection_quadratic([1, 2, 3], [2, 3, 4]) == [2, 3]
assert intersection_linear([1, 2, 3], [2, 3, 4]) == [2, 3]
assert intersection_linear([], [1]) == []
assert intersection_quadratic([1], []) == []

random.seed(42)

print(f"{'N = M':>8} | {'O(N*M), c':>12} | {'O(N+M), c':>12} | {'Прискорення':>11} | Збіг")
print("-" * 60)

for size in SIZES:
    first = random.sample(range(size * 4), size)
    second = random.sample(range(size * 4), size)

    slow_time, slow_result = measure(intersection_quadratic, first, second)
    fast_time, fast_result = measure(intersection_linear, first, second)

    print(f"{size:>8} | {slow_time:>12.6f} | {fast_time:>12.6f} | {slow_time / fast_time:>10.1f}x | {slow_result == fast_result}")