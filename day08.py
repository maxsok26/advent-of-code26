
def fillPool(pool, N):
    pool += (pool[N-1:2*N-1])[::-1]
    return pool


# MAIN
#seed="abcde"
#start=60
#length=8

seed="spwrnjck"
start=1680
length=16

#length = 100000000000000 + length
pool=seed
needed_len = start + length
N=1
while len(pool) < needed_len:
    pool=fillPool(pool, N)
    print(pool)
    N += 1
password = pool[start-1:start+length-1]
print(password)
#assert password == "dceacbed"
