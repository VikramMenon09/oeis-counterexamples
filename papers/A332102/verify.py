# Conjecture (OEIS A332102): the least m with 2 m^n <= Sum_{k<m} k^n is round(n/log(3/2) + 3).
# Everything below is exact rational / integer arithmetic.
from fractions import Fraction as F
DATA = [3,5,8,10,13,15,18,20,23,25,28,30,33,35,38,40,42,45,47,50,52,55,57,60,62,65,67,70]
DIG = 5200                                      # working precision in decimal digits
ONE = 10**DIG

def log32():                                    # integers lo <= 10^DIG log(3/2) <= hi
    s, t, i = 0, 2*ONE//5, 0                    # log(3/2) = 2 atanh(1/5)
    while t:
        s += t//(2*i + 1); t //= 25; i += 1
    return s - 1, s + 2*i + 2
Llo, Lhi = log32()

def rounded(n):                                 # round(n/log(3/2) + 3), certified
    lo = (2*n*ONE + 7*Lhi)//(2*Lhi); hi = (2*n*ONE + 7*Llo)//(2*Llo)
    assert lo == hi
    return lo

m = 1                                           # the conjecture holds for n <= 250
for n in range(251):
    while 2*m**n > sum(k**n for k in range(1, m)): m += 1
    if n < len(DATA): assert m == DATA[n]
    assert m == rounded(n)

# convergent P/Q of 1/log(3/2) with index 3107
def cf(a, b):
    while b:
        q, r = divmod(a, b); yield q; a, b = b, r
p0, q0, P, Q = 0, 1, 1, 0
for i, (u, v) in enumerate(zip(cf(ONE, Lhi), cf(ONE, Llo))):
    assert u == v                               # quotient is certified by both bounds
    if i == 3108: break
    p0, q0, P, Q = P, Q, u*P + p0, u*Q + q0
print("next partial quotient:", u)
assert u == 632 and P % 2 == 1 and Q % 2 == 0
n, k = Q//2, (P + 5)//2
assert rounded(n) == k
print("digits of n:", len(str(n)), " n =", str(n)[:20], "...", str(n)[-20:])

# upper bound for S = Sum_{j<k} (1 - j/k)^n, rounded up to multiples of 10^-DIG
def up(x): return F(-((-x.numerator*ONE)//x.denominator), ONE)
def dn(x): return F(x.numerator*ONE//x.denominator, ONE)
t = F(n, k); uu = F(Lhi, ONE) - t               # x = exp(-n/k) = (2/3) exp(L - n/k)
assert 0 < uu < 1
x = up(F(2, 3)*(1 + uu + uu**2/2 + uu**3))      # x >= exp(-n/k)
w = F(2, 3)                                     # w <= exp(-n/k)
def A(m, x):                                    # Sum_{j>=1} j^m x^j
    E = {0: [1], 1: [1], 2: [1, 1], 3: [1, 4, 1], 4: [1, 11, 11, 1], 5: [1, 26, 66, 26, 1],
         6: [1, 57, 302, 302, 57, 1]}[m]
    return x*sum(c*x**i for i, c in enumerate(E))/(1 - x)**(m + 1)
lowx = dn(F(2, 3)*(1 + F(Llo, ONE) - t))        # lower bound for exp(-n/k), as e^u >= 1+u
assert w < lowx < x
S = (up(A(0, x)) - dn(t*A(2, lowx)/(2*k)) - dn(t*A(3, lowx)/(3*k*k))
     + up(t*t*(A(4, x)/(8*k*k) + A(5, x)/(6*k**3) + A(6, x)/(18*k**4))))
gap = 2 - S
assert gap > 0                                  # so 2 k^n > Sum_{j<k} j^n and a(n) != k
print("(2 - S) k^2 >=", float(gap*k*k))

# method 2: independent interval evaluation of the sum itself (python-flint)
try:
    from flint import arb, ctx
    ctx.prec = 18000                            # n and k^2 use 4900 digits of cancellation
    s, j = arb(0), 1
    while True:
        term = (n*(1 - arb(j)/k).log()).exp(); s += term; j += 1
        if term < arb(10)**-3400: break
    s += term*3                                 # tail: ratios are below exp(-n/k) < 0.67
    assert s < 2
    print("interval check: (2 - S) k^2 =", float((2 - s)*k*k), " terms:", j)
except ImportError:
    print("python-flint not installed: second method skipped")
print("VERIFIED")
