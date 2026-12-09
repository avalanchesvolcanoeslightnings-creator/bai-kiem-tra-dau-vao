n = int(input())
#chuyen doi cac so thanh nhi phan: 0 -> 0; 1 -> 1; 2 -> 10; 3 -> 11; 4 -> 100; ...
cnt = 0;
for i in range(1 << n):
    if (i & (i >> 1)) == 0:
        print(f"{i:0{n}b}")
        cnt += 1
print(cnt)
# 3 -> 000,001,010,100,101, 5
# 2 -> 00, 01, 10, 3
# 1 -> 0,1,2
