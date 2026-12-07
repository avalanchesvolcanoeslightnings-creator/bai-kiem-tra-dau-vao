n=int(input())
# n even -> sum = 2 + 4 + 6 + ... + n. n
# n odd -> sum = 2 + 4 + ... + n-1
k = k - k%2
print(k * (k+1) // 4)
