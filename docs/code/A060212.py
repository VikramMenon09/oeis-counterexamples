# Conjecture (OEIS A060212, White 2023): the n-th prime q with 6q-1, 6q+1 both prime
# is ~ f(n) = n log(n) log(n log n) log(log n).  A sieve bound gives a(n)/f(n) -> oo.
# This script checks the data two ways and tabulates a(n)/f(n).
from math import log
DATA = [2, 3, 5, 7, 17, 23, 47, 103, 107, 137, 283, 313, 347, 373, 397, 443, 467, 577,
        593, 653, 773, 787, 907, 1033, 1117, 1423, 1433, 1613, 1823, 2027, 2063, 2137,
        2153, 2203, 2287, 2293, 2333, 2347, 2677, 2903, 3257, 3307, 3407, 3413, 3593,
        3623, 3673, 3923]
X = 7 * 10**6
def isprime(n):              # deterministic Miller-Rabin below 3.2*10^9
    if n < 2: return False
    for p in (2, 3, 5, 7):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for b in (2, 3, 5, 7):
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

# method 1: sieve of Eratosthenes up to 6X+1
s = bytearray([1]) * (6 * X + 2)
s[0] = s[1] = 0
for p in range(2, int((6 * X + 1)**0.5) + 1):
    if s[p]: s[p*p::p] = bytes(len(range(p * p, 6 * X + 2, p)))
A = [q for q in range(2, X) if s[q] and s[6*q - 1] and s[6*q + 1]]
assert A[:len(DATA)] == DATA and A[9999] == 6641077
# method 2: Miller-Rabin
B = [q for q in range(2, 10**6) if isprime(q) and isprime(6*q - 1) and isprime(6*q + 1)]
assert B == A[:len(B)]
assert B[999] == 342143

# number of roots of q(6q-1)(6q+1) mod p is below p, as the sieve theorem requires
for p in (2, 3, 5, 7, 11, 13):
    r = sum(q * (6*q - 1) * (6*q + 1) % p == 0 for q in range(p))
    assert r == (1 if p < 5 else 3) and r < p

f = lambda n: n * log(n) * log(n * log(n)) * log(log(n))
for n in (100, 1000, 10000):
    q = A[n - 1]
    print("n = %d  a(n) = %d  a(n)/f(n) = %.3f" % (n, q, q / f(n)))
print("VERIFIED")
