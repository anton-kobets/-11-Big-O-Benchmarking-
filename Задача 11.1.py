import time

SIZES = [1_000, 10_000, 100_000, 1_000_000]
LOOKUPS = 100


def measure(container, target):
    start = time.perf_counter()
    for _ in range(LOOKUPS):
        target in container
    return time.perf_counter() - start


print(f"Пошук елемента, якого немає в колекції (найгірший випадок), {LOOKUPS} пошуків")
print(f"{'N':>10} | {'list, c':>12} | {'set, c':>12} | {'list / set':>10}")
print("-" * 52)

for size in SIZES:
    data_list = list(range(size))
    data_set = set(data_list)
    missing = -1

    list_time = measure(data_list, missing)
    set_time = measure(data_set, missing)

    print(f"{size:>10} | {list_time:>12.6f} | {set_time:>12.6f} | {list_time / set_time:>10.1f}")