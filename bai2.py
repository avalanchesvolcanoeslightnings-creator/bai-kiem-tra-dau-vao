from collections import Counter
arr = list(map(int, input().split()))
if not arr:
    print()
else:
    counts = Counter(arr)
    max_freq = max(counts.values())
    best_num = min(num for num, freq in counts.items() if freq == max_freq)
    print(best_num, max_freq)
# 5 4 5 -> 5 2
