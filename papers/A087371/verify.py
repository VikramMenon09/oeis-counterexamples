# Conjecture (OEIS A087371): there is a finite M with a(n) < M for all n, where a(n) is the
# least k with 10^k + 2n - 1 a prime > 10, or 0 if there is no such k.
from math import prod
from cypari import pari                       # isprime(): proven primality (APR-CL)
pari.allocatemem(256*10**6, silent=True)
from sympy import isprime as bpsw, n_order, primerange
from sympy.ntheory.modular import crt
DATA = [1,1,0,1,1,0,1,0,0,1,1,0,0,1,0,1,1,0,1,2,0,1,0,0,1,1,0,0,1,0,1,1,0,2,
        1,0,1,0,0,1,2,0,0,1,0,1,1,0,1,1,0,1,0,0,3,2,0,0,1,0,1,2,0,1,1,0,2,0,
        0,1,1,0,0,1,0,2,1,0,1,4,0,1,0,0,1,1,0,0,2,0,1,1,0,1,1,0,2,0,0,6,1,0,0,2,0]

def composite(N): return pow(3, N - 1, N) != 1   # a Fermat witness proves N composite

def a(n, cap):
    m = 2*n - 1
    if (m + 1) % 3 == 0 or m % 5 == 0:         # 3 | 10^k+m for all k, or 5 | 10^k+m (k >= 1)
        return 0
    for k in range(1, cap):                    # k = 0 never works: 1 + m is even and > 2
        N = 10**k + m
        if not composite(N) and pari.isprime(N): return k
    return None

assert [a(n, 10) for n in range(1, len(DATA) + 1)] == DATA
assert all(a(n, 10) is not None and a(n, 10) <= 6 for n in range(1, 176))
# a(176) = 263: Method A (Fermat witnesses + proven primality) vs Method B (BPSW scan).
m = 351
assert all(composite(10**k + m) for k in range(1, 263)) and pari.isprime(10**263 + m)
assert next(k for k in range(1, 400) if bpsw(10**k + m)) == 263
print("a(176) = 263; a(n) <= 6 for n < 176")

# The construction in the proof, for K = 24: residues mod small primes p (with ord_p(10)
# not dividing K - k) force p | 10^k + m for every k < K, while 10^K + m stays coprime to L.
K = 24; mods, res, cov = [], [], set()
for k in range(K):
    if k in cov: continue
    p = next(p for p in primerange(7, 1000) if p not in mods and (K - k) % n_order(10, p))
    mods.append(p); res.append(-pow(10, k, p) % p)
    cov |= set(range(k, K, n_order(10, p)))
r, L = map(int, crt(mods + [2], res + [1]))
m = r
while not bpsw(10**K + m): m += L
assert mods == [17, 7, 13, 11, 19, 23, 29, 31, 41] and m == 2534783238901
for k in range(K):                             # explicit factor for every k < K
    N = 10**k + m
    assert any(N % p == 0 and N > p for p in mods), k
    assert not bpsw(N)
assert pari.isprime(10**K + m)
print("n =", (m + 1)//2, "has a(n) =", K, "; covering primes", mods)
print("VERIFIED")
