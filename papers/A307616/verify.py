# A307616: a(n) = least k such that i/gcd(i,k) is 1 or a prime power for all i <= n.
# Conjecture (Neder 2019): for n >= 20, a(n) = a(n-1) * (value of A284600, an integer).
from math import gcd, isqrt
from itertools import count

def ispp(m):                       # 1 or a prime power
    if m == 1: return True
    p = next((d for d in range(2, isqrt(m) + 1) if m % d == 0), m)
    while m % p == 0: m //= p
    return m == 1

def A284600(m):                    # m / (largest prime power dividing m)
    best, r, p = 1, m, 2
    while r > 1:
        q = 1
        while r % p == 0: r //= p; q *= p
        best = max(best, q); p += 1
    return m // best

DATA = [1]*5 + [2]*6 + [4]*3 + [6]*5 + [12]*15 + [60]*21 + [120]*7 + [360]*7
N = 220
PP = [False] + [ispp(m) for m in range(1, N + 1)]

# Method A: the definition, trying every k = 1, 2, 3, ... for every n
def direct(n):
    return next(k for k in count(1) if all(PP[i // gcd(i, k)] for i in range(n, 0, -1)))
A = [None] + [direct(n) for n in range(1, 99)]
assert A[1:len(DATA) + 1] == DATA

# Method B: x_p = p^(v_p(k)+1) must satisfy x_p*x_q > n for all p < q <= n;
# depth-first search over exponents, minimising the product of x_p/p
def search(n):
    ps = [p for p in range(2, n + 1) if all(p % d for d in range(2, p))]
    best = [None]
    def go(j, k, xs):
        if best[0] is not None and k >= best[0]: return
        if j == len(ps): best[0] = k; return
        p = ps[j]; x = p; f = 1
        while True:
            if all(x * y > n for y in xs):
                go(j + 1, k * f, xs + [x])
            if x > n: break
            x *= p; f *= p
    go(0, 1, [])
    return best[0]
for n in range(2, 99): assert search(n) == A[n], n

assert A[76] == 360 and A[77] == 840 and 840 % 360 != 0
pred = lambda n: A[n-1] * A284600(n // gcd(A[n-1], n))   # reading that fits the data
assert all(pred(n) == A[n] for n in range(20, 77))
assert pred(77) == 2520
assert A[19] * A284600(A[19] // gcd(A[19], 20)) == 6 and A[20] == 12  # literal text
assert all(A[n] % A[n-1] == 0 for n in range(20, 99) if n != 77)
print("a(76) = 360, a(77) = 840, predicted 2520")
print("VERIFIED")
