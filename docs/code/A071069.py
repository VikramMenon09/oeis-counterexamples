# OEIS A071069: a(n) = min { A070923(k) : n^3 < k < (n+1)^3 }, where
# A070923(k) = ceil(k^(2/3))^3 - k^2 is the least x^3 - k^2 >= 0.
# Weak conjecture (Cloitre, 2002): a(n) > n for every n.
# We show a(606) = 207, coming from 367806^3 - 223063347^2 = 207.
from math import isqrt

DATA = [2,4,11,13,7,28,47,49,74,76,60,109,146,148,191,193,207,207,233,301,362,364,
        63,433,506,212,587,174,674,368,503,769,866,766,971,368,1082,1071,1199,1201,
        1322,648,1144,1453,1586,535,508,944,991,1478,2027,2029,215]

def icbrt(m):                         # floor(m^(1/3)), exact
    r = int(round(m ** (1/3)))
    while r**3 > m: r -= 1
    while (r+1)**3 <= m: r += 1
    return r

def A070923(k):                       # least x^3 - k^2 >= 0
    x = icbrt(k*k - 1) + 1
    return x**3 - k*k

def a(n):                             # method 1: the definition, k by k
    return min(A070923(k) for k in range(n**3 + 1, (n+1)**3))

assert [a(n) for n in range(1, 54)] == DATA
x, y = 367806, 223063347
assert x**3 - y**2 == 207 and (x-1)**3 < y**2 and 606**3 < y < 607**3
assert A070923(y) == 207
print("a(606) =", a(606))
assert a(606) == 207 < 606

# method 2: scan by x. If A070923(k) = d <= n = floor(k^(1/3)) < k, then
# x = ceil(k^(2/3)) and k = isqrt(x^3) (as (k+1)^2 - k^2 > d), so every
# such k appears below. All k < 607^3 have x <= 607^2.
hits = []
for x in range(2, 607**2 + 1):
    k = isqrt(x**3); d = x**3 - k*k
    if d and (x-1)**3 < k*k:
        n = icbrt(k)
        if n**3 != k and d <= n: hits.append((n, d, x, k))
print("all k < 607^3 with A070923(k) <= floor(k^(1/3)):", hits)
assert hits == [(606, 207, 367806, 223063347)]   # so n = 606 is the first failure
print("VERIFIED")
