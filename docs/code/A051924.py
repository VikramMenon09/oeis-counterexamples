# Verify a counterexample to the conjecture of G. Detlefs in OEIS A051924:
#   a(n) = C(2n,n) - C(2n-2,n-1);  "a(n) mod n^2 = n+2 iff n is an odd prime".
# We show a(n) mod n^2 = n+2 for the composite n = 16843^2 = 283686649.
import time
from math import comb
import numpy as np

t0 = time.time()
DATA = [1, 4, 14, 50, 182, 672, 2508, 9438, 35750, 136136, 520676, 1998724,
        7696444, 29716000, 115000920, 445962870, 1732525830, 6741529080,
        26270128500, 102501265020, 400411345620, 1565841089280, 6129331763880,
        24014172955500, 94163002754652, 369507926510352]
a = lambda n: comb(2*n, n) - comb(2*n - 2, n - 1)
assert [a(n) for n in range(1, 27)] == DATA
isprime = lambda n: n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
for n in range(1, 3001):                      # the conjecture holds for small n
    assert (a(n) % n**2 == n + 2) == (n % 2 == 1 and isprime(n))

p = 16843
n, M = p * p, p**4                            # n^2 = p^4
assert isprime(p) and n == 283686649

# Method A (proof route): p is a Wolstenholme prime, C(2p-1,p-1) == 1 mod p^4,
# and Lemma 2 of the paper gives C(2n,n) == C(2p,p) mod p^4.
assert comb(2*p - 1, p - 1) % M == 1

# Method B (direct): C(2n,n) mod p^4 from the definition, as the product of the
# p-free parts of n+1..2n divided by that of 1..n.  A residue mod p^4 = n^2 is
# held as hi*n + lo with hi, lo < n < 2^29, so all products fit in 64 bits.
N = np.uint64(n)
def mul(h1, l1, h2, l2):
    c = l1 * l2
    return (h1 * l2 + h2 * l1 + c // N) % N, c % N
def pfree_product(lo_, hi_, CH=1 << 22):
    acc, v_p = 1, 0
    for s in range(lo_, hi_, CH):
        v = np.arange(s, min(s + CH, hi_), dtype=np.uint64)
        for _ in range(3):                    # every value is < 2p^2 < p^3
            m = v % np.uint64(p) == 0
            v_p += int(m.sum()); v[m] //= np.uint64(p)
        h, l = v // N, v % N
        while l.size > 1:
            if l.size & 1:
                h = np.append(h, np.uint64(0)); l = np.append(l, np.uint64(1))
            h, l = mul(h[0::2], l[0::2], h[1::2], l[1::2])
        acc = acc * (int(h[0]) * n + int(l[0])) % M
    return acc, v_p
num, vn = pfree_product(n + 1, 2*n + 1)
den, vd = pfree_product(1, n + 1)
assert vn == vd                               # p does not divide C(2n,n)
C2n = num * pow(den, -1, M) % M               # C(2n,n) mod n^2
assert C2n == 2 == comb(2*p, p) % M           # agrees with Method A
# C(2n-2,n-1) = C(2n,n) * n / (2(2n-1)) exactly, so modulo n^2:
C2n2 = C2n * n * pow(2 * (2*n - 1), -1, M) % M
r = (C2n - C2n2) % M
print("n =", n, " a(n) mod n^2 =", r, " n+2 =", n + 2)
assert r == n + 2 and not isprime(n)
print("time %.1f s" % (time.time() - t0))
print("VERIFIED")
