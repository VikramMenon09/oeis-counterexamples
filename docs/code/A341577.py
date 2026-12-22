# Conjecture (OEIS A341577, Paulovic 2021): for integers a, b > 1 put x = log(a)log(b),
# c = |x - round(x)|, d = c/|c - 1/(ab)|; then d is smallest at a = 658, b = 1398.
# Counterexample: a = 3, b = 306122684745179089832222075 gives a smaller d.
from fractions import Fraction as F
import time
t0 = time.time()

def atanh_iv(t, eps):                    # rational interval containing atanh(t), 0 <= t <= 1/3
    s, p, j = F(0), t, 0
    while True:
        s += p / (2*j + 1)
        p *= t * t; j += 1
        if p < eps: return s, s + p * F(9, 8)      # tail <= p/(1-t^2), t^2 <= 1/9

def log_iv(n, eps):                      # method 1: exact rationals, ln n = k ln 2 + ln(n/2^k)
    k = n.bit_length() - 1
    l2lo, l2hi = atanh_iv(F(1, 3), eps)
    r = F(n, 2**k)
    rlo, rhi = atanh_iv((r - 1) / (r + 1), eps)
    return 2*k*l2lo + 2*rlo, 2*k*l2hi + 2*rhi

def mul(I, J): return (I[0]*J[0], I[1]*J[1])          # both intervals are positive

def d_iv(a, b, eps):
    xlo, xhi = mul(log_iv(a, eps), log_iv(b, eps))
    m = round(xlo); assert round(xhi) == m              # nearest integer is certain
    clo, chi = (xlo - m, xhi - m) if xlo >= m else (m - xhi, m - xlo)
    assert clo >= 0
    u = F(1, a*b)
    assert chi < u                                   # so |c - u| = u - c
    return clo / (u - clo), chi / (u - chi), m

eps = F(1, 10**120)
# DATA: decimal digits of log(658) log(1398)
DATA = [4,6,9,9,9,9,9,9,9,9,7,1,8,6,0,0,2,6,6,5,7,8,0,2,5,9,3,6,0,2,8,7,9,9,9,6,8,0,2,1,
        9,7,9,4,4,6,4,3,4,7,3,5,5,3,4,9,5,1,3,7,1,9,7,8,6,8,4,2,9,3,2,3,8,1,3,8,4,6,3,7,
        0,9,8,0,7,4,9,9,5,3,7,9,2,1,4,1,4]
xlo, xhi = mul(log_iv(658, eps), log_iv(1398, eps))
N = len(DATA) - 2
lo, hi = xlo * 10**N, xhi * 10**N
assert int(lo) == int(hi)                        # floor of 10^N x is certain
assert [int(ch) for ch in str(int(lo))] == DATA
d0lo, d0hi, m0 = d_iv(658, 1398, eps)
assert m0 == 47

a, b = 3, 306122684745179089832222075
d1lo, d1hi, m1 = d_iv(a, b, eps)
assert m1 == 67 and d1hi < d0lo
print("d(658,1398) in [%.10f, %.10f]" % (d0lo, d0hi))
print("d(3,%d) in [%.10f, %.10f]" % (b, d1lo, d1hi))

# method 2: python-flint ball arithmetic, independent of the series above
try:
    from flint import arb, ctx
    ctx.prec = 400
    def d_arb(a, b):
        x = arb(a).log() * arb(b).log(); m = (x + arb(0.5)).floor().unique_fmpz()
        c = abs(x - m); return c / abs(c - 1 / (arb(a) * arb(b)))
    assert d_arb(3, b) < d_arb(658, 1398)
    print("flint check passed")
except ImportError:
    print("python-flint not installed; second method skipped")
print("%.2f s" % (time.time() - t0))
print("VERIFIED")
