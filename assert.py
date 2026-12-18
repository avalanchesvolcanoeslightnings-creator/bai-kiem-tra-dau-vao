import math
#assert 10 // 3 == 3.
#assert binh_phuong(3) == 9 bắt được lỗi, nhưng assert binh_phuong(2) == 4 không bắt được lỗi vì 2 * 2 = 2 ^ 2. Nên dùng nhiều ví dụ để bắt lỗi chắc chắn hơn, và cũng nên thêm trường hợp đặc biệt
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
assert la_so_nguyen_to(1) == False
assert la_so_nguyen_to(0) == False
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
assert dem_nguyen_am("") == 0.
def trung_binh(a):
    return sum(a) / len(a)
a = [[1,2,2], [3,4], [9,12,20]]
assert trung_binh([1, 2, 3]) == 2
assert trung_binh([36, 37, 38]) == 37
assert trung_binh([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]) == 9.5
def do_dai(a):
    n = 0
    for x in a:
        n += x * x
    return math.sqrt(n)
assert abs(do_dai([3, 4]) - 5) < 1e-9
assert abs(do_dai([1,2,2]) - 3) < 1e-9
assert abs(do_dai([9, 12, 20]) - 25) < 1e-9
def lon_nhat(a):
    m = a[0]
    for x in a:
        if x > m:
            m = x
    return m
assert lon_nhat([-1]) == -1
assert lon_nhat([-5, 2, 33, 3]) == 33
assert lon_nhat([3, 4]) == 4
assert lon_nhat([5,6,7,8,-5,12,15,14,-11,13,16,12]) == 16
def so_chan(n):
    listn =[]
    for x in range(1, n+1):
        if (x % 2 == 0):
            listn += [x]
    return listn
assert so_chan(1) == []
assert so_chan(5) == [2, 4]
assert so_chan(6) == [2, 4, 6]
assert so_chan(7) == [2, 4, 6]
assert so_chan(8) == [2, 4, 6, 8]
assert so_chan(9) == [2, 4, 6, 8]
#for x in a:
#    print("assert f(" + str(x) + ")" + " == " + str(f(x)))
print("Tất cả dòng đều đúng!")
