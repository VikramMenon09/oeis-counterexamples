# Conjecture (OEIS A120427, Selle 2022): if a(n) lists the even legs of primitive
# Pythagorean triangles in order (with multiplicity), then a(n)/n -> 1/pi.
# We check the data, count N(Y) = #{n : a(n) <= Y} two ways, and check the
# lower bound used in the proof that a(n)/n -> 0.
from math import gcd, isqrt
import time
t0 = time.time()
DATA = [4,8,12,12,16,20,20,24,24,28,28,32,36,36,40,40,44,44,48,48,52,52,56,56,60,60,60,60,
        64,68,68,72,72,76,76,80,80,84,84,84,84,88,88,92,92,96,96,100,100,104,104,108,108,
        112,112,116,116,120,120,120,120,124,124,128]

def legs(Y):                 # even legs 2mn <= Y, m > n >= 1, gcd 1, m - n odd
    return sorted(2*m*n for n in range(1, Y) for m in range(n + 1, Y // (2*n) + 1)
                  if (m - n) % 2 and gcd(m, n) == 1)

assert legs(128)[:len(DATA)] == DATA
# parametrisation from the entry: x = r^2+2rk+2k^2, y = 2k(k+r): x-y, x+y squares
for r in range(1, 40, 2):
    for k in range(1, 40):
        if gcd(r, k) == 1:
            x, y = r*r + 2*r*k + 2*k*k, 2*k*(k + r)
            assert isqrt(x - y)**2 == x - y and isqrt(x + y)**2 == x + y

def odd_primes_of(n):
    ps, q = [], 2
    while q * q <= n:
        if n % q == 0:
            if q > 2: ps.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 2: ps.append(n)
    return ps

def N_mobius(Y):             # method 2: inclusion-exclusion over odd divisors of n
    tot, n = 0, 1
    while 2*n*(n + 1) <= Y:
        B, eps, ps = Y // (2*n), 1 - n % 2, odd_primes_of(n)
        c = lambda X, d: ((X // d) + 1) // 2 if eps else (X // d) // 2
        for mask in range(1 << len(ps)):
            d, s = 1, 1
            for i, p in enumerate(ps):
                if mask >> i & 1: d *= p; s = -s
            tot += s * (c(B, d) - c(n, d))
        n += 1
    return tot

for Y in (10**3, 10**4, 10**5, 3*10**5):
    assert N_mobius(Y) == len(legs(Y))
assert [N_mobius(10**k) for k in (6, 7, 8)] == [1413908, 16471962, 188049889]

# Lemma of the proof: for odd prime p, #{m even, p < m <= Y/(2p), p !| m} >= Y/(6p) - p/2 - 1
for p in (3, 5, 7, 11, 13, 101):
    for Y in (10**4, 10**6, 12345678):
        c = sum(1 for m in range(p + 1, Y // (2*p) + 1) if m % 2 == 0 and m % p)
        assert 6*p*c >= Y - 3*p*p - 6*p
for k in range(4, 9):
    Y = 10**k
    print("Y = 10^%d  N(Y) = %d  Y/N(Y) = %.4f" % (k, N_mobius(Y), Y / N_mobius(Y)))
print("%.1f s" % (time.time() - t0))
print("VERIFIED")
