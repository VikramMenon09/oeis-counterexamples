# OEIS A252782: a(n) = [x^n] prod_k 1/(1 - x^k)^(k^n).
# Conjecture (Kotesovec 2016): a(n)^(1/n^2) -> exp(exp(-1)) = 1.444667861...
# True limit: 3^(1/3) = 1.442249570..., from  3^(n m)/m^m <= a(n) <= 2^(n-1) 3^(n^2/3), m = floor(n/3).
from fractions import Fraction as F
from math import comb, prod
from collections import Counter

DATA = [1, 1, 5, 36, 490, 12729, 689896, 70223666, 13803604854, 5567490203192, 4386006155453382, 6711625359213752077, 21048250447828058144403, 131214686495783317936950378, 1603891839732647136012816743764, 40296598014204065945778862754895836]

def weight(N, m):                   # choices of m parts among N colours
    return comb(N + m - 1, m)

def by_product(n):                  # Method 1: multiply the truncated power series
    c = [1] + [0]*n
    for k in range(1, n+1):
        w = [weight(k**n, m) for m in range(n//k + 1)]
        c = [sum(w[m]*c[j-m*k] for m in range(j//k + 1)) for j in range(n+1)]
    return c[n]

def partitions(n, top):
    if n == 0: yield []
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n-k, k): yield [k] + rest

def by_partitions(n):               # Method 2: sum over partitions; also checks each term
    tot = 0; count = 0
    for p in partitions(n, n):
        t = prod(weight(k**n, m) for k, m in Counter(p).items())
        assert t <= prod(p)**n and prod(p)**3 <= 3**n
        tot += t; count += 1
    assert count <= 2**max(n-1, 0)
    return tot

assert [by_product(n) for n in range(len(DATA))] == DATA
assert all(by_product(n) == by_partitions(n) for n in range(31))
print("DATA reproduced; both methods agree for n <= 30")

for n in list(range(3, 81)) + [120, 180, 240]:       # the two-sided bound, exact integers
    a = by_product(n); m = n//3
    assert a*m**m >= 3**(n*m)
    assert a**3 <= 8**(n-1) * 3**(n*n)
print("3^(nm)/m^m <= a(n) <= 2^(n-1) 3^(n^2/3) for n = 3..80, 120, 180, 240")

# Certified separation of the constants: 3^(1/3) < 1.44225 < 1.44466 < exp(exp(-1)).
hi, lo = F(144225, 10**5), F(144466, 10**5)
assert hi**3 > 3
einv = sum(F((-1)**k, prod(range(1, k+1))) for k in range(16))     # odd last index: below 1/e
assert sum(einv**k / prod(range(1, k+1)) for k in range(16)) > lo
# From n = 416 on, a(n)^(1/n^2) < 2^(1/n) * 1.44225 < 1.44466.
assert 2 * hi**416 < lo**416
print("a(n)^(1/n^2) < 1.44466 < exp(exp(-1)) for every n >= 416")
print("VERIFIED")
