# Conjecture (OEIS A070961, Cloitre 2002): for a(n) = #{k <= n : Omega(k) != Omega(n)},
# lim sup a(n)/n = 1 and lim inf a(n)/n = 0.7...   In fact a(n)/n -> 1 (see proof).
# This script checks the data and tabulates the slow rise of the minimum of a(n)/n.
from fractions import Fraction as F
DATA = [0, 1, 1, 3, 2, 4, 3, 7, 6, 6, 6, 10, 7, 9, 9, 15, 10, 15, 11, 16, 14, 14, 14,
        22, 16, 16, 22, 22, 19, 23, 20, 31, 22, 22, 22, 33, 25, 24, 24, 36, 28, 34,
        29, 35, 35, 30, 32, 46, 32, 39, 33, 40, 37, 49, 36, 50, 37, 37, 42, 53, 43,
        40, 50, 63, 42, 52, 48, 53, 45, 54, 51, 69, 52, 49]
N = 10**6
def omega_td(n):             # method 2: Omega by trial division
    c, p = 0, 2
    while p * p <= n:
        while n % p == 0: n //= p; c += 1
        p += 1
    return c + (n > 1)

# method 1: Omega by smallest prime factor sieve
spf = list(range(N + 1))
for p in range(2, 1001):
    if spf[p] == p:
        for m in range(p * p, N + 1, p):
            if spf[m] == m: spf[m] = p
om = bytearray(N + 1)
for n in range(2, N + 1): om[n] = om[n // spf[n]] + 1
del spf
assert all(om[n] == omega_td(n) for n in range(1, 20001))
assert [sum(omega_td(k) != omega_td(n) for k in range(1, n + 1))
        for n in range(1, len(DATA) + 1)] == DATA

cnt, best, lo = [0] * 32, None, 10
prev = F(0)
for n in range(1, N + 1):
    cnt[om[n]] += 1          # a(n) = n - cnt[Omega(n)]
    if n <= len(DATA): assert n - cnt[om[n]] == DATA[n - 1]
    if n >= 10:
        a = n - cnt[om[n]]
        if best is None or a * best[1] < best[0] * n: best = (a, n)
        if n == 10 * lo:
            r = F(*best)
            print("min of a(n)/n on (%d, %d]: %.4f at n = %d" % (lo, n, r, best[1]))
            assert r > prev
            prev, best, lo = r, None, n
print("largest share of one value of Omega up to 10^6: %.4f" % (max(cnt) / N))
print("VERIFIED")
