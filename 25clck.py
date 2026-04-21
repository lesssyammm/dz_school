# 4556054
# 4556805
# 4558124
# 4558712
# 4559054
def s(n):
    a = set()
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            a.add(d)
            a.add(n // d)
    return a
def p(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True
def k(n):
    a = set()
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            if p(d):
                a.add(d)
            if p(n // d):
                a.add(n // d)
    return a
count = 0
for n in range(4_555_706, 10_000_000):
    S = sum(s(n))
    K = len(k(n))
    if n % 10 != 3:
        if n > (S + K) and (n - (S + K)) % 100 == 23:
            print(n)
            count += 1
            if count == 5:break
