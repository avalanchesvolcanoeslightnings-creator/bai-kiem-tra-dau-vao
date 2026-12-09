n = int(input())
#chuyen doi cac so thanh nhi phan: 1 -> 1; 2 -> 10; 3 -> 11; 4 -> 100; ...
for i in range(1 << n):
    print(f"{i:0{n}b}")
#tinh logic cua day so nguyen base-k tuong tu nhau
print(1 << n)