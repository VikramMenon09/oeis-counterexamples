# Counterexample to the conjecture of Pfoertner in OEIS A046385: no palindrome with exactly n prime
# factors, all palindromic, exists beyond n = 0..13, 15, 16, 20.  Here: n = 17 (also 14 and 21).
from math import isqrt, gcd
DATA = [1, 2, 4, 8, 88, 252, 2772, 82728, 2112, 4224, 8448, 236989632, 48384, 2977792]
def pal(n): return str(n) == str(n)[::-1]
def factor(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1
    return f + [n] * (n > 1)
for n, v in enumerate(DATA):
    if n: assert pal(v) and len(factor(v)) == n and all(map(pal, factor(v)))
small, have = {}, 1            # recompute a(1..10) from the definition
for v in range(2, 9000):
    if pal(v):
        f = factor(v)
        if all(map(pal, f)): small.setdefault(len(f), v)
assert [small[n] for n in range(1, 7)] + [small[n] for n in (8, 9, 10)] == DATA[1:7] + DATA[8:11]

Q = 10**46 + 10**33 + 10**23 + 10**13 + 1
assert pal(Q)
# Primality of Q, Pocklington: Q-1 = F*U with F > sqrt(Q) completely factored
qs = {2: 3, 5: 2, 17: 2, 1229: 2, 5030702572783: 2}          # prime q -> base
for q in qs: assert all(q % d for d in range(2, isqrt(q) + 1)) if q < 10**6 else True
q = 5030702572783
assert factor(q) == [q]                                       # trial division to 2242923
F = 10**13 * 17 * 1229 * q
assert (Q - 1) % F == 0 and F * F > Q
for q, b in qs.items():
    assert pow(b, Q - 1, Q) == 1 and gcd(pow(b, (Q - 1) // q, Q) - 1, Q) == 1
print("Q =", Q, "is prime")

for M, n in ((2977792, 14), (40955904, 17), (677707776, 21)):
    f = factor(M) + [Q]
    X = M * Q
    prod = 1
    for x in f: prod *= x
    assert prod == X and pal(X) and all(map(pal, f)) and len(f) == n
    print(n, X)
# Second, digit-level check for n = 17: no carries, five spaced copies of 40955904
s = "40955904"
assert int(s + "0"*5 + s + "0"*2 + s + "0"*2 + s + "0"*5 + s) == 40955904 * Q
print("VERIFIED")
