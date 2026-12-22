# OEIS A079063: a(n) = least k with sqrt(prime(n+k)) - sqrt(prime(n)) > 1.
# Conjecture (Cloitre 2003): a(n) > 0.4*sqrt(n) for all large n, with
# limsup a(n)/sqrt(n) = 0.75..., liminf = 0.46...  We exhibit n with
# a(n) < 0.4*sqrt(n) (the paper proves a(n)/sqrt(n) -> 0).
from math import isqrt, factorial
from fractions import Fraction

DATA = [3,3,2,3,3,3,3,2,3,3,4,4,4,3,4,4,5,4,5,4,4,4,4,5,6,5,4,4,3,3,5,5,5,5,
        6,5,6,5,6,7,6,5,5,4,4,4,7,7,7,6,6,6,6,8,7,7,6,5,6,6,6,5,6,6,6,6,7,7,
        8,7,7,7,7,7,6,7,6,7,7,8,8,9,9,8,8,7,8,8,8,7,7,8,7,6,6,6,5,6,6,8,8,9,9,10]

def far(p, q):          # sqrt(q) - sqrt(p) > 1  <=>  q - p - 1 > 2 sqrt(p), exactly
    d = q - p - 1
    return d > 0 and d * d > 4 * p

def small_primes(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, N + 1, i)))
    return [i for i in range(N + 1) if s[i]]

P = small_primes(2000)
a = []
for n in range(1, len(DATA) + 1):
    p, k = P[n-1], 1
    while not far(p, P[n-1+k]): k += 1
    a.append(k)
assert a == DATA

def is_prime(n):        # deterministic Miller-Rabin, bases 2..37: valid for n < 3.18e23
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for b in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

p = 10**13 + 1
while not is_prime(p): p += 1        # p = prime(n) with n = pi(10^13) + 1
U = p + 1 + isqrt(4 * p)             # primes q <= U are exactly those with sqrt(q)-sqrt(p) <= 1
assert not far(p, U) and far(p, U + 1)

# method 1: segmented sieve of (p, U]
seg = bytearray([1]) * (U - p)       # index i <-> p + 1 + i
for q in small_primes(isqrt(U)):
    st = max(q * q, (p + 1 + q - 1) // q * q)
    seg[st - p - 1::q] = bytearray(len(range(st - p - 1, U - p, q)))
c1 = sum(seg)
# method 2: Miller-Rabin on every candidate prime to 30
c2 = sum(1 for m in range(p + 1, U + 1) if m % 2 and m % 3 and m % 5 and is_prime(m))
assert c1 == c2
k = c1 + 1                           # a(n) = 1 + #{primes in (p, U]}
# n = pi(p) > p/log p (Rosser-Schoenfeld, p >= 17) and log p < 30, since e^30 > p:
assert sum(Fraction(30**j, factorial(j)) for j in range(80)) > p
assert 30 * k * k < Fraction(16, 100) * p   # hence k^2 < 0.16 * p/log p < 0.16 * n
print("p =", p, " a(n) =", k, " a(n)^2*30/p =", float(Fraction(30 * k * k, p)))
print("VERIFIED")
