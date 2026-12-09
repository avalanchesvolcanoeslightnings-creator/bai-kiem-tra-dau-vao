def tich_vo_huong(a,b):
    product = 0
    for i in range (len(a)):
        product += a[i] * b[i]
    return product
assert tich_vo_huong([2, 3], [4, -1]) == 5
assert tich_vo_huong([1, 2], [3, 4]) == 11
assert tich_vo_huong([1, 2, 3], [3, 4, 5]) == 26

a = list(map(int, input().split()))
b = list(map(int, input().split()))
#tich vo huong = a[1]b[1] + a[2]b[2] + ... + a[n]b[n] voi n chieu
#dam bao thoa man len(a) == len(b)

print(tich_vo_huong(a,b))
# a = [2,3]; b = [4,-1] -> a · b = 2*4 + 3*(-1) = 5
# a = [1,2]; b = [3,4] -> a · b = 1*3 + 2*4 = 11
# a = [1,2,3]; b = [3,4,5] -> a · b = 1*3 + 2*4 + 3*5 = 26
