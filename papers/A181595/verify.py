# Counterexample to Conjecture 3 in OEIS A181595 (near-perfect numbers): an abundance d that is
# not a power of 2 is "suitable" for at most one entry. Here d = 136 serves both 9112 and 172923592.
from math import isqrt
DATA = [12, 18, 20, 24, 40, 56, 88, 104, 196, 224, 234, 368, 464, 650, 992, 1504, 1888, 1952,
        3724, 5624, 9112, 11096, 13736, 15376, 15872, 16256, 17816, 24448, 28544, 30592,
        32128, 77744, 98048, 122624, 128768, 130304, 174592, 396896, 507392, 521728, 522752, 537248]
def isprime(n): return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))
# Method 1: divisor-sum sieve reproduces DATA and finds the abundances
N = 537248
s = [0] * (N + 1)
for i in range(1, N + 1):
    for j in range(i, N + 1, i): s[j] += i
terms = [n for n in range(1, N + 1) if 0 < s[n] - 2 * n < n and n % (s[n] - 2 * n) == 0]
assert terms == DATA
assert s[9112] - 2 * 9112 == 136
# Method 2: sigma by trial-division factorization, for both entries
def sigma(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            t = 1
            while n % p == 0: n //= p; t = t * p + 1
            r *= t
        p += 1
    return r * (n + 1) if n > 1 else r
for n in (9112, 172923592):
    d = sigma(n) - 2 * n
    assert d == 136 and n % d == 0 and d < n
assert 9112 == 136 * 67 and 172923592 == 136 * 137 * 9281
assert all(isprime(p) for p in (17, 67, 137, 9281))
# Method 3: the Diophantine derivation. n = 136 m with gcd(m, 2*17) = 1 has abundance 136
# iff 135 sigma(m) = 136 m + 68. m = p prime: p = 67. m = p q: (p - 135)(q - 135) = 18292.
assert 135 * 68 == 136 * 67 + 68
sols = []
for u in range(1, isqrt(18292) + 1):
    if 18292 % u == 0:
        p, q = u + 135, 18292 // u + 135
        if isprime(p) and isprime(q) and p != q and p % 2 and p != 17 and q != 17: sols.append((p, q))
assert sols == [(137, 9281)]
assert 135 * (137 + 1) * (9281 + 1) == 136 * 137 * 9281 + 68
print("d = 136 = 2^3 * 17 is the abundance of 9112 = 136*67 and of 172923592 = 136*137*9281")
print("VERIFIED")
