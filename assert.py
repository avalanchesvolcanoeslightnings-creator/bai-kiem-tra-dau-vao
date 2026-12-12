import math
#assert 10 // 3 == 3.3
#assert binh_phuong(3) == 9 vi 2*2 = 
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
assert la_so_nguyen_to(2) == True
assert la_so_nguyen_to(3) == True
assert la_so_nguyen_to(4) == False
assert la_so_nguyen_to(5) == True
assert la_so_nguyen_to(6) == False
def dem_nguyen_am(s):
    cnt1 = 0
    for x in range(len(s)):
        if s[x] in {"a","e","i","o","u","A","E","I","O","U"}:
            cnt1 += 1
    return cnt1
assert dem_nguyen_am("Avalanches") == 4
assert dem_nguyen_am("Volcanoes") == 4
assert dem_nguyen_am("Lightnings") == 2

def trung_binh(a):
    return sum(a) / len(a)
a = [[1,2,2], [3,4], [9,12,20]]
assert trung_binh([1, 2, 3]) == 2.0
assert trung_binh([36, 67, 69]) == 57.333333333333336
assert trung_binh([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]) == 9.5
def do_dai(a):
    n = 0
    for x in a:
        n += x * x
    return math.sqrt(n)
assert do_dai([1, 2, 2]) == 3.0
assert do_dai([3, 4]) == 5.0
assert do_dai([9, 12, 20]) == 25.0
def so_chan(n):
    listn =[]
    for x in range(1, n+1):
        if (x % 2 == 0):
            listn += [x]
    return listn
assert so_chan(5) == [2, 4]
assert so_chan(6) == [2, 4, 6]
assert so_chan(7) == [2, 4, 6]
assert so_chan(8) == [2, 4, 6, 8]
assert so_chan(9) == [2, 4, 6, 8]
#for x in a:
#    print("assert f(" + str(x) + ")" + " == " + str(f(x)))
print("Tất cả dòng đều đúng!")
