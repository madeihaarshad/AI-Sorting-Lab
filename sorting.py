import heapq
import time

def print_heading():
    print("\n" + "═" * 70)
    print("  SMART SORTING FRAMEWORK  ".center(70))
    print("═" * 70 + "\n")

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    log = [("Step", "Array State")]
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
            log.append((f"Pass {i+1}, j={j}", str(arr)))
        if not swapped:
            log.append(("Early Exit", f"Sorted at pass {i+1}"))
            break
    return arr, log

def selection_sort(arr):
    arr = arr.copy()
    log = [("Step", "Array State")]
    for i in range(len(arr)):
        m = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[m]:
                m = j
        arr[i], arr[m] = arr[m], arr[i]
        log.append((f"Pass {i+1}, min={arr[i]}", str(arr)))
    return arr, log

def insertion_sort(arr):
    arr = arr.copy()
    log = [("Step", "Array State")]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        log.append((f"Pass {i}, key={key}", str(arr)))
    return arr, log

def heap_sort(arr):
    heap = arr.copy()
    heapq.heapify(heap)
    result = []
    log = [("Step", "Sorted So Far")]
    step = 1
    while heap:
        val = heapq.heappop(heap)
        result.append(val)
        log.append((f"Step {step}, pop={val}", str(result)))
        step += 1
    return result, log

def merge_sort(arr, log, depth=0):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid], log, depth + 1)
    right = merge_sort(arr[mid:], log, depth + 1)
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged += left[i:] + right[j:]
    log.append((f"Merge (d={depth})", f"{left} + {right} → {merged}"))
    return merged

def merge_sort_wrapper(arr):
    log = [("Step", "Merge Operation")]
    return merge_sort(arr, log), log

def quick_sort(arr, log, depth=0):
    if len(arr) <= 1:
        return arr
    pivot  = arr[len(arr) // 2]
    left   = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right  = [x for x in arr if x > pivot]
    log.append((f"Pivot={pivot} (d={depth})", f"L={left} M={middle} R={right}"))
    return quick_sort(left, log, depth+1) + middle + quick_sort(right, log, depth+1)

def quick_sort_wrapper(arr):
    log = [("Step", "Partition State")]
    return quick_sort(arr.copy(), log), log

def builtin_sort(arr):
    log = [("Step", "Detail"), ("Built-in", "Python's Timsort (O(n log n))")]
    return sorted(arr), log

def analyze_data(arr):
    n = len(arr)
    sp = sum(1 for i in range(n-1) if arr[i] <= arr[i+1])
    rp = sum(1 for i in range(n-1) if arr[i] >  arr[i+1])
    spct = round(sp / (n-1) * 100, 1) if n > 1 else 100
    rpct = round(rp / (n-1) * 100, 1) if n > 1 else 0
    dup  = round((1 - len(set(arr)) / n) * 100, 1)
    return {
        'n': n, 'sorted_pct': spct, 'nearly_sorted': spct >= 85,
        'dup_ratio': dup, 'has_duplicates': dup > 30,
        'reverse_pct': rpct, 'nearly_reverse': rpct >= 85
    }

def select_algorithm(d):
    n = d['n']
    if n <= 5:
        return "Bubble Sort",    bubble_sort,          f"Small dataset ({n} elements) - Bubble Sort shows sorting process clearly", ("O(n)", "O(n²)", "O(n²)")
    if n <= 8:
        return "Insertion Sort", insertion_sort,        f"Small dataset ({n} elements) - Simple algorithm with low overhead",       ("O(n)", "O(n²)", "O(n²)")
    if d['nearly_reverse'] and n > 15:
        return "Heap Sort",      heap_sort,             f"{d['reverse_pct']}% reverse ordered - Heap Sort handles this efficiently", ("O(n log n)", "O(n log n)", "O(n log n)")
    if 26 <= n <= 35 and d['dup_ratio'] > 30:
        return "Quick Sort",     quick_sort_wrapper,    f"Dataset with {d['dup_ratio']}% duplicates - Quick Sort handles duplicates well", ("O(n log n)", "O(n log n)", "O(n²)")
    if d['nearly_sorted'] and n <= 30:
        return "Bubble Sort",    bubble_sort,           f"{d['sorted_pct']}% sorted - Bubble Sort will exit early after few passes", ("O(n)", "O(n²)", "O(n²)")
    if 16 <= n <= 25:
        return "Merge Sort",     merge_sort_wrapper,    f"Medium dataset ({n} elements) - Guaranteed O(n log n) performance",       ("O(n log n)", "O(n log n)", "O(n log n)")
    if d['has_duplicates'] and n <= 30:
        return "Selection Sort", selection_sort,        f"{d['dup_ratio']}% duplicates - Selection Sort minimizes swaps",           ("O(n²)", "O(n²)", "O(n²)")
    return     "Built-in Sort",  builtin_sort,          f"Dataset - Python's optimized Timsort",                                    ("O(n log n)", "O(n log n)", "O(n log n)")

def print_table(rows, title):
    c1 = max(len(str(r[0])) for r in rows) + 2
    c2 = max(len(str(r[1])) for r in rows) + 2
    pad = max(0, (80 - c1 - c2 - 3) // 2) * " "
    print(pad + "┌" + "─"*c1 + "┬" + "─"*c2 + "┐")
    print(pad + "│" + f" {title} ".center(c1+c2+1) + "│")
    print(pad + "├" + "─"*c1 + "┼" + "─"*c2 + "┤")
    for i, (label, value) in enumerate(rows):
        print(pad + f"│ {str(label):<{c1-2}} │ {str(value):<{c2-2}} │")
        if i < len(rows) - 1:
            print(pad + "├" + "─"*c1 + "┼" + "─"*c2 + "┤")
    print(pad + "└" + "─"*c1 + "┴" + "─"*c2 + "┘")

def print_steps(log, algo_name):
    if not log:
        return
    c1 = max(max(len(str(s)) for s, _ in log) + 2, 12)
    c2 = max(max(len(str(v)) for _, v in log) + 2, 20)
    pad = max(0, (80 - c1 - c2 - 3) // 2) * " "
    print(f"\n{algo_name} — Step by Step".center(80))
    print(pad + "┌" + "─"*c1 + "┬" + "─"*c2 + "┐")
    for i, (step, state) in enumerate(log):
        print(pad + f"│ {str(step)[:c1-2]:<{c1-2}} │ {str(state)[:c2-2]:<{c2-2}} │")
        if i < len(log) - 1:
            print(pad + "├" + "─"*c1 + "┼" + "─"*c2 + "┤")
    print(pad + "└" + "─"*c1 + "┴" + "─"*c2 + "┘")

def smart_sort(arr):
    data = analyze_data(arr)
    algo_name, algo_func, reason, (best, avg, worst) = select_algorithm(data)

    start = time.perf_counter()
    result, log = algo_func(arr)
    elapsed = (time.perf_counter() - start) * 1000

    if log and len(log) <= 20:
        print_steps(log, algo_name)
    elif log:
        print(f"\n{algo_name} - Showing first 10 of {len(log)} steps:".center(80))
        print_steps(log[:10], algo_name)

    print_table([
        ("Input Size",         f"{data['n']} elements"),
        ("Already Sorted",     f"{data['sorted_pct']}%"),
        ("Duplicates",         f"{data['dup_ratio']}%"),
        ("Selected Algorithm", algo_name),
        ("Best Case",          best),
        ("Average Case",       avg),
        ("Worst Case",         worst),
        ("Selection Reason",   reason),
    ], "SMART SORTING ANALYSIS")
    print(f"\n{'Time Taken: ' + str(round(elapsed, 4)) + ' ms':^80}\n")
    return result

def main():
    print_heading()
    while True:
        n = int(input("How many elements do you want to sort? "))
        print(f"Enter {n} numbers (space-separated):")
        while True:
            try:
                raw = input().strip().split()
                arr = [int(x) for x in raw]
                if len(arr) != n:
                    print(f"Please enter exactly {n} numbers. Try again:")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter numbers only. Try again:")

        print("\nOriginal list:", arr)
        sorted_list = smart_sort(arr)
        print("Sorted list  :", sorted_list)

        again = input("\nDo you want to sort another array? (y/n): ").strip().lower()
        if again != 'y':
            print("\n" + "═" * 70)
            print("  THANK YOU FOR USING SMART SORTING FRAMEWORK  ".center(70))
            print("═" * 70 + "\n")
            break

if __name__ == "__main__":
    main()
