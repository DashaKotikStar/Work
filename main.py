from time import time

for n in [20000, 40000, 60000, 80000, 100000, 120000, 140000, 160000, 180000, 200000]:
    print(f"\n--- {n} повторений ---")

    # 1. append
    start = time()
    arr = []
    for _ in range(n):
        arr.append(5)
    stop = time()
    t_append = stop - start
    print(f"append: {t_append:.10f}")

    # 2. pop с конца
    start = time()
    arr = [5] * n
    for _ in range(n):
        arr.pop()
    stop = time()
    t_pop = stop - start
    print(f"pop: {t_pop:.10f}")

    # 3. insert(0, 5) — в начало
    start = time()
    arr = []
    for _ in range(n):
        arr.insert(0, 5)
    stop = time()
    t_insert = stop - start
    print(f"insert(0, 5): {t_insert:.10f}")

    # 4. pop(0) — с начала
    start = time()
    arr = [5] * n
    for _ in range(n):
        arr.pop(0)
    stop = time()
    t_pop0 = stop - start
    print(f"pop(0): {t_pop0:.10f}")

    # Вывод
    print(f"# {n:,} {t_append:.10f} {t_pop:.10f} {t_insert:.10f} {t_pop0:.10f}")