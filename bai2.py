from collections import Counter
# co the sort, roi xet phan tu nho nhat, nhung co cach khac dung counter
arr = list(map(int, input().split()))
def f(arr):
    if not arr:
        print()
    else:
        counts = Counter(arr)
        max_freq = max(counts.values())
        best_num = min(num for num, freq in counts.items() if freq == max_freq)
        return best_num, max_freq
assert f([5, 4, 5]) == (5, 2)
assert f([1, 1, 2, 3, 4, 5, 5]) == (1, 2)
assert f([1, 1, 2, 3, 3, 3, 4]) == (3, 3)
x, y = f(arr)
print(x,y)
# O(n)
# 5 4 5 -> 5 2
# 1 1 2 3 4 5 5 -> 1 2
# 1 1 2 3 3 3 4 -> 3 3
