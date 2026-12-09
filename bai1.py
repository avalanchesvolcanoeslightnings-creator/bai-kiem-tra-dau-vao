n=int(input())
# n even -> sum = 2 + 4 + 6 + ... + n
# n odd -> sum = 2 + 4 + ... + n-1
def f(n):
  k = n - n%2
  return k * (k+2) // 4
print(f(n))
# O(1)
# 5 -> 6
# 6 -> 12
# 9 -> 20
