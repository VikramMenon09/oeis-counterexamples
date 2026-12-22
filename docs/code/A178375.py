# Counterexample to the conjecture in OEIS A178375: records of a(n) are consecutive primes, where
# a(n) = greatest common prime divisor of L(n)-1 (Lucas) and P(n) (Perrin), or 1.
from math import gcd, isqrt
DATA = [2, 3, 2, 5, 1, 7, 2, 3, 1, 11, 1, 13, 1, 1, 2, 17, 1, 19, 1, 1, 2, 23, 1, 5, 1, 3, 1, 29, 1, 31, 2,
        7, 1, 3, 1, 37, 1, 7, 1, 41, 1, 43, 2, 1, 2, 47, 1, 7, 2, 1, 3, 53, 1, 7, 1, 1, 2, 59, 1, 61, 1, 1,
        2, 7, 1, 67, 3, 1, 1, 71, 1, 73, 2, 1, 1, 5, 1, 79, 1, 7, 1, 83, 1, 2, 2, 7, 2, 89, 1]
def isprime(n): return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
def largest_prime(g):
    best, d = 1, 2
    while d * d <= g:
        while g % d == 0: g //= d; best = d
        d += 1
    return max(best, g)
# Method 1: exact big integers
L0, L1, P = 2, 1, (3, 0, 2)
a = {}
for n in range(0, 412):
    if n >= 2: a[n] = largest_prime(gcd(L0 - 1, P[0]))
    L0, L1, P = L1, L0 + L1, (P[1], P[2], P[0] + P[1])
assert [a[n] for n in range(2, len(DATA) + 2)] == DATA
rec, records = 0, []
for n in range(2, 412):
    if a[n] > rec: rec = a[n]; records.append((n, rec))
primes = [p for p in range(2, 1232) if isprime(p)]
assert [r for _, r in records[:-1]] == primes[:primes.index(409) + 1]
assert records[-2:] == [(409, 409), (411, 1231)]
print("records end ... 401, 409, 1231 at n = 411; the primes 419, ..., 1229 are skipped")

# Method 2: work modulo 1231, where both characteristic polynomials split completely
q = 1231
assert isprime(q) and q - 1 == 3 * 410
r = [x for x in range(q) if (x*x - x - 1) % q == 0]
s = [x for x in range(q) if (x**3 - x - 1) % q == 0]
assert r == [270, 962] and s == [122, 342, 767]
assert all(pow(x, 410, q) == 1 for x in r + s)
assert (sum(pow(x, 411, q) for x in r) - 1) % q == 0
assert sum(pow(x, 411, q) for x in s) % q == 0
print("VERIFIED")
