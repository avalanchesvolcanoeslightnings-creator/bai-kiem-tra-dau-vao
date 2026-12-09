n=int(input())
# n even -> sum = 2 + 4 + 6 + ... + n
# n odd -> sum = 2 + 4 + ... + n-1
k = n - n%2
print(k * (k+2) // 4)
# O(1)
# 5 -> 6
# 6 -> 12
# 9 -> 20
