# OEIS A223911: tiered orders on n labelled nodes.  Conjecture (Kotesovec 2015):
# r(n) = a(n) sqrt(n) / 2^(n^2/4+3n/2) -> c = theta_3(2^(-1/4)) / (sqrt(pi) 2^(1/4)) = 2.020039...
# In fact r(n) has two limits, one for even n and one for odd n, and c is their mean.
from fractions import Fraction as F
from math import comb, factorial, prod, isqrt
from mpmath import mp, mpf, sqrt, pi
mp.dps = 60
DATA = [1, 1, 3, 13, 111, 1381, 25623, 678133, 26169951, 1447456261, 114973232583,
        13034314621813, 2103826463800911, 481932523110975301, 156356753093586913143,
        71729530379673590609653, 46471511649877647638694591, 42487759521494442057018000901,
        54781291469300608901184153800103]
NMAX = 200

# f(i,j): bipartite graphs with parts i, j and no isolated vertex.
f = [[0]*(NMAX+1) for _ in range(NMAX+1)]
for i in range(1, NMAX+1):
    for j in range(i, NMAX+1-i):
        f[i][j] = f[j][i] = sum((-1)**(i-k)*comb(i, k)*((1 << k)-1)**j for k in range(1, i+1))

# Method 1: recursion on the size k of the top level.
T = [[0]*(NMAX+1) for _ in range(NMAX+1)]
a = [1]
for n in range(1, NMAX+1):
    T[n][n] = 1
    for k in range(1, n):
        T[n][k] = comb(n, k)*sum(T[n-k][j]*f[j][k] for j in range(1, n-k+1))
    a.append(sum(T[n]))
assert a[:len(DATA)] == DATA

# Method 2: the entry formula, a sum over all compositions of n.
def comps(n):
    if n == 0: yield ()
    for k in range(1, n+1):
        for r in comps(n-k): yield (k,) + r
for n in range(1, 13):
    assert a[n] == sum(factorial(n)//prod(map(factorial, c)) *
                       prod(f[x][y] for x, y in zip(c, c[1:])) for c in comps(n))
print("DATA reproduced; recursion and composition sum agree for n <= 12")

# P(n) = sum_m C(n,m) 2^((m+1)(n-m)) is the main term; a(n)/P(n) -> 1.
P = lambda n: sum(comb(n, m) << ((m+1)*(n-m)) for m in range(n+1))
for n in (50, 100, 150, 200):
    print("n =", n, " a(n)/P(n) - 1 =", mp.nstr(mpf(a[n])/P(n) - 1, 5))
assert abs(F(a[200], P(200)) - 1) < F(1, 10**8)

# Certified gap: A = sum 2^(-k^2), B = sum 2^(-(k+1/2)^2) = 2^(-1/4) S, S = sum 2^(-k^2-k).
A_lo = 1 + 2*sum(F(1, 2**(k*k)) for k in range(1, 12))
S_hi = 2*sum(F(1, 2**(k*k+k)) for k in range(12)) + F(1, 2**100)
q_hi = F(isqrt(isqrt(10**160 // 2)) + 1, 10**40)          # above 2^(-1/4)
assert q_hi**4 > F(1, 2)
gap = A_lo - q_hi*S_hi
print("A - B >", float(gap))
assert gap > F(55, 10**7)

# Numerical check of both limits: Richardson extrapolation in 1/n of the exact P(n), by parity.
r = lambda n: mpf(P(n))*sqrt(mpf(n))/mpf(2)**(mpf(n*n)/4 + mpf(3*n)/2)
def extrap(ns):                     # value at 1/n = 0 of the interpolating polynomial
    return sum(r(n)*prod(mpf(n)/(n-m) for m in ns if m != n) for n in ns)
scale = sqrt(2/pi)*mpf(2)**mpf("0.25")
A = 1 + 2*sum(mpf(2)**(-k*k) for k in range(1, 20))
B = 2*sum(mpf(2)**(-(k+mpf("0.5"))**2) for k in range(20))
even, odd = extrap(range(300, 1001, 100)), extrap(range(301, 1002, 100))
c = (1 + 2*sum(mpf(2)**(-mpf(k*k)/4) for k in range(1, 40)))/(sqrt(pi)*mpf(2)**mpf("0.25"))
print("even: extrapolated", mp.nstr(even, 12), " proved", mp.nstr(scale*B, 12))
print("odd : extrapolated", mp.nstr(odd, 12), " proved", mp.nstr(scale*A, 12))
print("conjectured c =", mp.nstr(c, 12))
assert abs(even - scale*B) < mpf(10)**-9 and abs(odd - scale*A) < mpf(10)**-9
assert abs(c - scale*(A+B)/2) < mpf(10)**-50
print("VERIFIED")
