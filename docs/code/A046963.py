# A046963: n such that |Y_0(n)| is below |Y_0| at the previous listed n.
from decimal import Decimal as D, getcontext
getcontext().prec = 70
PI = D("3.14159265358979323846264338327950288419716939937510582097494459")
GAMMA = D("0.57721566490153286060651209008240243104215933593992359880576723")
DATA = [1,4,26,29,51,73,95,117,139,161,183] + \
 [538] + list(range(893, 11189, 355))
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
def G_small(n):                   # sqrt(pi n) Y_0(n) by the power series, 70 digits
    t, h, J, H = D(1), D(0), D(1), D(0)
    for k in range(1, 200):
        t *= -D(n*n) / (4*k*k); h += D(1)/k; J += t; H -= h*t
    return int(2/PI * ((D(n)/2).ln()*J + GAMMA*J + H) * (PI*n).sqrt() * ONE), ONE >> 90
def G_large(n, c, s):             # Hankel expansion, remainder <= first omitted terms
    t = [ONE*p // (q * n**k) for k, (p, q) in enumerate(AK)]
    P, Q = t[0] - t[2] + t[4], -t[1] + t[3] - t[5]
    err = 2*(t[6] + t[7]) + (1 << 40)
    return ((s - c)*P + (c + s)*Q) >> 256, err
def records(limit):
    c, s, out, best = C1, S1, [], None
    for n in range(1, limit + 1):
        if n > 1: c, s = (c*C1 - s*S1) >> 256, (s*C1 + c*S1) >> 256
        g, e = G_small(n) if n < 60 else G_large(n, c, s)
        g = abs(g); assert g > e
        lo, hi = (g - e)**2, (g + e)**2
        if best is None or hi * best[2] < best[0] * n:   # |Y_0(n)| < |Y_0(last)|
            out.append(n); best = (lo, hi, n)
        else: assert lo * best[2] > best[1] * n          # certainly larger
    return out
R = records(26500)
assert R[:len(DATA)] == DATA
assert len(R) == 84 and R[80:] == [25033, 25388, 25743, 26431]   # R[n] is a(n)
print("a(82), a(83) =", R[82], R[83])
# second method: Miller backward recurrence for J_m(n) and the Neumann series
# Y_0 = (2/pi)(ln(n/2)+gamma) J_0 - (4/pi) sum_{k>=1} (-1)^k J_{2k}/k
def Y0(n):
    m = n + 3000 + n % 2; a, b, norm, S = D(0), D(1), D(0), D(0)   # J_{m+1}, J_m
    while m:
        if m % 2 == 0: norm += 2*b; S += (-1)**(m//2) * b / (m//2)
        a, b = b, 2*m*b/n - a; m -= 1
    J = b / (norm + b)
    return 2/PI * ((D(n)/2).ln() + GAMMA) * J - 4/PI * S / (norm + b)
y = [abs(Y0(n)) for n in (25743, 26098, 26431)]
print("|Y_0| at 25743, 26098, 26431:", [float(x) for x in y])
assert y[2] < y[0] < y[1]
print("VERIFIED")
