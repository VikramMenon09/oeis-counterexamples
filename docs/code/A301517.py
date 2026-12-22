# Conjecture (OEIS A301517, Lagneau 2018): if r = (sum of nonsquarefree divisors of k) /
# (sum of squarefree divisors of k) is a perfect square, then r = p^2 with p prime.
from math import isqrt

DATA = [8,24,27,32,40,54,56,88,96,104,120,125,128,135,136,152,160,168,184,189,216,
        224,232,243,248,250,264,270,280,296,297,312,328,343,344,351,352,375,376,378,
        384,408,416,424,440,456,459,472,480,486,488,512,513,520]

def isprime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))

def squarefree(d):
    return all(d % (q*q) for q in range(2, isqrt(d) + 1))

def sums_brute(k):                       # method 1: enumerate divisors
    divs = set()
    for d in range(1, isqrt(k) + 1):
        if k % d == 0: divs |= {d, k // d}
    sf = sum(d for d in divs if squarefree(d))
    return sum(divs) - sf, sf             # (nonsquarefree sum, squarefree sum)

def factor(k):
    f, q = {}, 2
    while q * q <= k:
        while k % q == 0: f[q] = f.get(q, 0) + 1; k //= q
        q += 1
    if k > 1: f[k] = f.get(k, 0) + 1
    return f

def sums_formula(k):                     # method 2: sigma(k) and prod (p+1)
    s = sf = 1
    for p, e in factor(k).items():
        s *= (p**(e + 1) - 1) // (p - 1); sf *= p + 1
    return s - sf, sf

def ratio(k, sums):
    ns, sf = sums(k)
    return ns // sf if ns > 0 and ns % sf == 0 else None

terms = [k for k in range(1, 521) if ratio(k, sums_formula) is not None]
assert terms == DATA
assert [k for k in range(1, 521) if ratio(k, sums_brute) is not None] == DATA
k = 19773000
assert factor(k) == {2: 3, 3: 2, 5: 3, 13: 3}
for sums in (sums_brute, sums_formula):
    ns, sf = sums(k)
    assert (ns, sf) == (72398592, 1008) and ns % sf == 0
r = ns // sf
print("k =", k, " r =", r, "=", isqrt(r), "^2,", isqrt(r), "prime?", isprime(isqrt(r)))
assert r == 268**2 and 268 == 4 * 67 and not isprime(268)
# every square ratio among the listed terms is a prime square, as the conjecture says
for t in DATA:
    r = ratio(t, sums_formula)
    if isqrt(r)**2 == r: assert isprime(isqrt(r))
print("VERIFIED")
