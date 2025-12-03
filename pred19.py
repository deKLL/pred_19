import time

class Odmeraj():
    def __enter__(self):
        self.t = time.time()
    def __exit__(self, *p):
        print('odmerany cas', round(time.time()-self.t, 4))

    

def sucet(n):
    vysl = 0
    for i in range(1, n+1):
        vysl = vysl + i
    return vysl

for n in range(5):
    print('pre n =', n, '***', end = ' ')
    with Odmeraj():
        sucet(n)
###
print('############')
def test(n):
    start = time.time()
    sucet(n)
    return time.time() - start

for i in range(5):
    print(f'{test(1005000):12.8f}')

###
print('############')
def zisti(zoz):
    pocet = 0
    for i in range(len(zoz)):
        for j in range(i + 1, len(zoz)):
            if zoz[i] == zoz[j]:
                pocet += 1
    return(pocet)

print(zisti([2,6, 7, 5, 4, 7, 8, 4, 1, 5, 9]))
# cas(n) = n + n - 1 + n - 2 + n - 3 + 1 = n*(n+1)/20

print('############')

def anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    zoz = list(s2)

    for z in s1:
        found = False
        for i in range(len(zoz)):
            if z == zoz[i]:
                zoz[i] = None
                found = True
                break
        if not found:
            return False
    return True


print(anagram('raketa', 'karate'))
print(anagram('lampa', 'palma'))
print(anagram('rieka', 'karol'))
