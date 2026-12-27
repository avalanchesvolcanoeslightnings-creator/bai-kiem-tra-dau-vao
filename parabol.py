def dinh_parabol(a,b,c):
    if a == 0:
        # neu a = 0 thi ko phai parabol
        return "not parabol"
    else:
        # tinh x
        x_ = -b / (2 * a)
        # tinh delta
        delta = b * b - 4 * a * c
        # tinh toa do y
        y_ = -delta / (4 * a)
        return (x_, y_)
assert dinh_parabol(1,2,3) == (-1, 2)
assert dinh_parabol(-1,-2,-3) == (-1, -2)
assert dinh_parabol(0,2,3) == "not parabol"
assert dinh_parabol(1,0,0) == (0, 0)
a,b,c = map(int, input().split())
print(dinh_parabol(a,b,c))
