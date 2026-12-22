# OEIS A090892: x >= 0 with floor(x*r*floor(x/r)) = floor(x/r*floor(x*r)), r = sqrt(2).
# Conjecture (Cloitre 2004): a(n) = 2n + O(1).  We exhibit n with a(n) - 2n = -102,
# using two independent exact counts C(X) = #{x <= X in the sequence}.
from math import isqrt

DATA = [0,1,2,3,6,9,10,12,13,16,17,19,20,23,26,27,30,33,34,36,37,40,43,44,47,
        50,51,53,54,57,58,60,61,64,67,68,70,71,74,75,77,78,81,84,85,88,91,92,
        94,95,98,99,101,102,105,108,109,111,112,115,116,118,119,122,125,126]

def direct(x):          # the definition, in exact integer arithmetic
    q, p = isqrt(x*x // 2), isqrt(2*x*x)           # floor(x/r), floor(x*r)
    return isqrt(2*x*x*q*q) == isqrt(x*x*p*p // 2)

def rule(x):            # Lemma 1: x < 2 or floor(x*sqrt 2) is even
    return x < 2 or isqrt(2*x*x) % 2 == 0

assert [x for x in range(127) if direct(x)] == DATA
assert all(direct(x) == rule(x) for x in range(200000))

def floor_sum(n, m, a, b):   # sum_{i<n} floor((a*i+b)/m), a, b >= 0
    s = 0
    while True:
        if a >= m: s += n*(n-1)//2*(a//m); a %= m
        if b >= m: s += n*(b//m); b %= m
        y = a*n + b
        if y < m: return s
        n, b, m, a = y//m, y % m, a, m

def C1(X):              # sum over x of [floor(x/r) - floor(x/r - 1/2)], x = 2..X
    if X < 2: return X + 1
    q = 10**(2*len(str(X)) + 6); p = isqrt(q*q // 2)     # 0 < 1/r - p/q < 1/q
    return 2 + floor_sum(X-1, q, p, 2*p) - floor_sum(X-1, 2*q, 2*p, 4*p - q)

def C2(X):              # dual count: x in [m*r, (2m+1)/r) for m = 0..M, plus x = 1
    if X < 2: return X + 1
    M = isqrt(X*X // 2)                                   # floor(X/r)
    s = 10**(2*len(str(X)) + 6); r = isqrt(2*s*s)        # 0 < r_ - r/s < 1/s
    full = floor_sum(M, 2*s, 2*r, r) - floor_sum(M, s, r, 0) + 1
    lo, hi = isqrt(2*M*M) + (M > 0), isqrt((2*M+1)**2 // 2)   # ceil(M r), floor((2M+1)/r)
    return 1 + full + max(0, min(X, hi) - lo + 1)

cnt, terms = 0, []
for X in range(20000):
    cnt += rule(X)
    if rule(X): terms.append(X)
    assert C1(X) == C2(X) == cnt
devs = [terms[n] - 2*n for n in range(5001)]       # the b-file range n = 0..5000
print("b-file range of a(n)-2n:", min(devs), max(devs))

X = 21669693148613788330547979729286307164015202768699465346081691992338845992696
assert rule(X) and C1(X) == C2(X)
n = C1(X) - 1                      # X = a(n)
print("n =", n)
print("a(n) - 2n =", X - 2*n)
assert X - 2*n == -102
print("VERIFIED")
