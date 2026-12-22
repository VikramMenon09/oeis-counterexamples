# A046960: n such that J_0(n) is positive and below all earlier listed values.
from decimal import Decimal as D, getcontext
getcontext().prec = 70
PI = D("3.14159265358979323846264338327950288419716939937510582097494459")
DATA = [1,2,6,12,21,37,40,84,128,172,882,1592,2302,3012,3722,4432,5142,5852,6562,
 7272,7982,8692,9402,10112,10822,11532,12242,12952,13662,14372,15082,15792,16502,
 17212,17922,18632,19342,20052,20762,21472]
ONE = 1 << 256                    # fixed point numbers, 256 fractional bits
def series(k):                    # k=0: cos 1, k=1: sin 1
    s, t, sg = 0, ONE, 1
    while t:
        s += sg * t; t //= (k + 1) * (k + 2); k += 2; sg = -sg
    return s
C1, S1 = series(0), series(1)
num, den = 1, 1                   # |a_k(0)| = (1*3*...*(2k-1))^2 / (k! 8^k), exact pairs
AK = [(1, 1)]
for k in range(1, 8):
    num *= (2*k - 1)**2; den *= 8*k; AK.append((num, den))
def G_small(n):                   # sqrt(pi n) J_0(n) by the power series, 70 digits
    t = s = D(1)
    for k in range(1, 200):
        t *= -D(n*n) / (4*k*k); s += t
    return int(s * (PI*n).sqrt() * ONE), ONE >> 90
def G_large(n, c, s):             # Hankel expansion, remainder <= first omitted terms
    t = [ONE*p // (q * n**k) for k, (p, q) in enumerate(AK)]
    P, Q = t[0] - t[2] + t[4], -t[1] + t[3] - t[5]
    err = 2*(t[6] + t[7]) + (1 << 40)
    return ((c + s)*P - (s - c)*Q) >> 256, err
def records(limit):
    c, s, out, best = C1, S1, [], None
    for n in range(1, limit + 1):
        if n > 1: c, s = (c*C1 - s*S1) >> 256, (s*C1 + c*S1) >> 256
        g, e = G_small(n) if n < 60 else G_large(n, c, s)
        assert abs(g) > e         # the sign is certain
        if g < 0: continue
        lo, hi = (g - e)**2, (g + e)**2
        if best is None or hi * best[2] < best[0] * n:   # J_0(n) < J_0(last)
            out.append(n); best = (lo, hi, n)
        else: assert lo * best[2] > best[1] * n          # certainly larger
    return out
R = records(130000)
assert R[:len(DATA)] == DATA
assert len(R) == 47 and R[43:] == [24312, 25022, 25732, 129725]   # R[n] is a(n)
print("a(45), a(46) =", R[45], R[46])
# second method: exact integer evaluation of sum (-1)^k (n^2/4)^k / k!^2
def J0_scaled(n, bits):           # J_0(n)*2^bits; terms stay below e^n < 2^(3n/2)
    g = 3*n//2 + 64; t = s = 1 << (bits + g); k = 1
    while t:
        t = t * n * n // (4*k*k); s += -t if k % 2 else t; k += 1
    return s >> g
u, v = J0_scaled(25732, 100), J0_scaled(26442, 100)
print("J_0(25732), J_0(26442) =", u / 2**100, v / 2**100)
assert v < 0 < u
print("VERIFIED")
