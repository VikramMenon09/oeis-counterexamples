# Conjecture (OEIS A071622): a(n) = -Sum_{k<=n} (-1)^floor((4/3)^k) > log(n)^2 for n > 2300.
from fractions import Fraction

DATA = [1,2,1,2,1,2,3,4,5,6,7,8,7,6,5,6,7,8,7,8,7,6,7,6,5,6,5,6,7,8,7,6,7,8,
        7,6,5,6,7,8,9,10,11,12,11,10,9,10,11,10,9,8,7,8,7,8,7,8,9,10,9,8,9,8]
N = 19000

def parities_direct(N):                    # floor(4^k / 3^k) with exact big integers
    p = q = 1
    for k in range(1, N + 1):
        p *= 4; q *= 3
        yield (p // q) & 1

def parities_carry(N):                     # f_k and r_k with 4^k = f_k 3^k + r_k
    f, r, q = 1, 0, 1
    for k in range(1, N + 1):
        c, r = divmod(4*r, q)              # 4^(k+1) = (4f + c) 3^k + r
        f, e = divmod(4*f + c, 3)
        r += e*q; q *= 3
        yield f & 1

def walk(par):
    s, out = 0, []
    for b in par:
        s += 1 if b else -1
        out.append(s)
    return out

def ln2_bounds(n, terms=60):               # rational bounds for log(n), n < 2^15
    def atanh_series(x):                   # 2*atanh(x) = log((1+x)/(1-x))
        t = 2*sum(x**(2*i+1)/(2*i+1) for i in range(terms))
        return t, t + 2*x**(2*terms+1)/((2*terms+1)*(1 - x*x))
    m = n.bit_length()
    lo2, hi2 = atanh_series(Fraction(1, 3))
    y = Fraction(2**m, n)                  # 1 < y <= 2
    lo, hi = atanh_series((y - 1)/(y + 1))
    return m*lo2 - hi, m*hi2 - lo

a = walk(parities_direct(N))
assert a[:len(DATA)] == DATA
assert a == walk(parities_carry(N))
n = 16954
lo, hi = ln2_bounds(n)
print("a(16954) =", a[n-1], "  log(16954)^2 >", float(lo**2))
assert a[n-1] == 94 and lo**2 > Fraction(948, 10) > 94
# minimality: a(m) > log(m)^2 for 2300 < m < 16954 (checked against the upper bound)
from math import log
for m in range(2301, n):
    if a[m-1] - log(m)**2 < 1:             # close cases are settled with exact bounds
        assert a[m-1] > ln2_bounds(m)[1]**2
first = next(k + 1 for k in range(N) if a[k] <= 0)
print("first n with a(n) <= 0:", first)
assert first == 18966
print("VERIFIED")
