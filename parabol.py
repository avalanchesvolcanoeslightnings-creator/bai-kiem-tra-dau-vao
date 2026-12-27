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
assert dinh_parabol(1,-4,3) == (2, -1)
assert dinh_parabol(-2,8,-5) == (2, 3)
assert dinh_parabol(0,2,3) == "not parabol"
assert abs(dinh_parabol(2, -3, 1)[0] - (3/4)) < 1e-9
assert abs(dinh_parabol(2, -3, 1)[1] - (-1/8)) < 1e-9
a,b,c = map(int, input().split())
print(dinh_parabol(a,b,c))
