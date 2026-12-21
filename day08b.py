from math import isqrt

def char_at(seed, X):
    k = len(seed)
    while X >= k:
        M = (1 + isqrt(8 * (X - k) + 1)) // 2
        X = (M - 1) * (M + 4) // 2 + k - X
        print(X)
    return seed[X]

def getPassword(seed, start, length):
    password = ""
    for i in range(length):
        password += char_at(seed, start + i - 1)
        print(i,password)
    return password

# MAIN
#seed="abcde"
#start=60
#length=8

seed="spwrnjck"
start=1680
length=16

start = 100000000000000 + start
password = getPassword(seed, start, length)
print(password)
#assert password == "dceacbed"
#assert password == "edebcaac"
