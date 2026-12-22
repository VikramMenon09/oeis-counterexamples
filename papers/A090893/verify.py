# OEIS A090893: x >= 0 with floor(x*r*floor(x/r)) = floor(x/r*floor(x*r)), r = sqrt(3).
# Conjecture (Cloitre 2004): a(n) = 3n + O(1).  We exhibit n with a(n) - 3n = -104,
# using two independent exact counts C(X) = #{x <= X in the sequence}.
from math import isqrt

DATA = [0,1,2,4,7,9,14,16,21,23,26,28,30,33,35,40,42,47,49,52,54,56,59,61,66,
        68,73,75,78,80,85,87,92,94,97,99,101,104,106,111,113,118,120,123,125,
        127,130,132,137,139,144,146,149,151,156,158,163,165,170,172,175,177]

def direct(x):          # the definition, in exact integer arithmetic
    q, p = isqrt(x*x // 3), isqrt(3*x*x)           # floor(x/r), floor(x*r)
    return isqrt(3*x*x*q*q) == isqrt(x*x*p*p // 3)

def rule(x):            # Lemma 1: x < 2 or 3 divides floor(x*sqrt 3)
    return x < 2 or isqrt(3*x*x) % 3 == 0

assert [x for x in range(178) if direct(x)] == DATA
assert all(direct(x) == rule(x) for x in range(200000))

def floor_sum(n, m, a, b):   # sum_{i<n} floor((a*i+b)/m), a, b >= 0
    s = 0
    while True:
        if a >= m: s += n*(n-1)//2*(a//m); a %= m
        if b >= m: s += n*(b//m); b %= m
        y = a*n + b
        if y < m: return s
        n, b, m, a = y//m, y % m, a, m

def C1(X):              # sum over x of [floor(x/r) - floor(x/r - 1/3)], x = 2..X
    if X < 2: return X + 1
    q = 10**(2*len(str(X)) + 6); p = isqrt(q*q // 3)     # 0 < 1/r - p/q < 1/q
    return 2 + floor_sum(X-1, q, p, 2*p) - floor_sum(X-1, 3*q, 3*p, 6*p - q)

def C2(X):              # dual count: x in [m*r, (3m+1)/r) for m = 0..M, plus x = 1
    if X < 2: return X + 1
    M = isqrt(X*X // 3)                                   # floor(X/r)
    s = 10**(2*len(str(X)) + 6); r = isqrt(3*s*s)        # 0 < r_ - r/s < 1/s
    full = floor_sum(M, 3*s, 3*r, r) - floor_sum(M, s, r, 0) + 1
    lo, hi = isqrt(3*M*M) + (M > 0), isqrt((3*M+1)**2 // 3)   # ceil(M r), floor((3M+1)/r)
    return 1 + full + max(0, min(X, hi) - lo + 1)

cnt = 0
for X in range(5000):
    cnt += rule(X)
    assert C1(X) == C2(X) == cnt

X = 1234960030599837928682339736709998512373739432964939784151
assert rule(X) and C1(X) == C2(X)
n = C1(X) - 1                      # X = a(n)
print("n =", n)
print("a(n) - 3n =", X - 3*n)
assert X - 3*n == -104
print("VERIFIED")
