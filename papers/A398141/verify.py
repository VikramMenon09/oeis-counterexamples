# Conjecture (OEIS A398141): every record-low index k of sin(k)^k after 0 is the numerator
# of a convergent or semiconvergent of Pi/2, or p + 2r for consecutive convergents p/q, r/s.
from mpmath import mp, iv, mpf, floor, sqrt, log, cos, sin, pi
mp.dps = 60; iv.dps = 60
DATA = [0,1,2,3,5,11,156167,364863,1406923,3699739,5992555,122925461,3083975227,2685575996367]
LIMIT = 2*10**17
al = pi/2
a, x = [], al                                   # continued fraction of Pi/2
for _ in range(80):
    t = int(floor(x)); a.append(t); x = 1/(x - t)
assert a[:6] == [1, 1, 1, 3, 31, 1]
P, Q = [1, a[0]], [0, 1]                        # P[i+1]/Q[i+1] = i-th convergent
for t in a[1:]:
    P.append(t*P[-1] + P[-2]); Q.append(t*Q[-1] + Q[-2])

def F(k):
    """For odd k with nearest m = round(k/(Pi/2)) == 3 mod 4: sin(k)^k = -exp(-F(k)),
    returned as a rigorous interval. Otherwise sin(k)^k >= 0 (or k is not close): None."""
    m = int(mp.nint(k/al))
    if k % 2 == 0 or m % 4 != 3: return None
    d = iv.mpf(k) - m*iv.pi/2
    return -k*iv.log(iv.cos(d))

def lt(u, v):                                   # certified u < v for intervals
    assert u.b < v.a or v.b < u.a, "undecided"
    return u.b < v.a

# Method A: complete search. -log cos d >= d^2/2, so a new record after value -exp(-Fr)
# needs |k - m Pi/2| < sqrt(2 Fr / k). Points (m, k) of this strip with j <= k < 2j are
# x*(Q_n, P_n) + y*(Q_{n+1}, P_{n+1}); we enumerate the finitely many (x, y).
rec = [0]; best = mpf(2)
for k in range(1, 12):                          # small k directly (values far apart)
    v = sin(k)**k
    if v < best: best = v; rec.append(k)
Fr = F(11); j = 12; ncand = 0
while j <= LIMIT:
    hi = 2*j; d0 = sqrt(2*mpf(Fr.b)/j)*mpf(1001)/1000; M = int(hi/al) + 2
    n = max(i for i in range(1, len(Q) - 2) if Q[i] <= 1/d0)
    en, en1 = P[n] - Q[n]*al, P[n+1] - Q[n+1]*al
    Y = int(M*abs(en) + d0*Q[n]) + 2; C = []
    for y in range(-Y, Y + 1):
        c, w = -y*en1/en, d0/abs(en)
        for xx in range(int(floor(c - w)), int(floor(c + w)) + 2):
            k, m = xx*P[n] + y*P[n+1], xx*Q[n] + y*Q[n+1]
            if j <= k < hi and abs(k - m*al) < d0: C.append(k)
    ncand += len(C)
    for k in sorted(C):
        f = F(k)
        if f is not None and lt(f, Fr): Fr = f; rec.append(k)
    j = hi
assert rec[:len(DATA)] == DATA
print("records up to 2e17:", rec[len(DATA):], " candidates tested:", ncand)

# Method B: the structured candidates i*P_n + j*P_{n-1} (small i, j) give the same records.
B = sorted({i*P[n] + jj*P[n-1] for n in range(1, 40) for i in range(0, 8) for jj in range(-6, 7)
            if 11 < i*P[n] + jj*P[n-1] <= LIMIT})
rec2, Fr = [], F(11)
for k in B:
    f = F(k)
    if f is not None and lt(f, Fr): Fr = f; rec2.append(k)
assert rec2 == rec[6:]

# The 20th term and why it is not of any conjectured form.
k = 54571758838729449
assert rec[19] == k and k == 3*P[33] and Q[33] % 4 == 1 and int(mp.nint(k/al)) == 3*Q[33]
forms = set(P[1:])
for n in range(1, 60):
    forms |= {P[n-1] + t*P[n] for t in range(a[n] + 1)}       # semiconvergents
    forms |= {P[n] + 2*P[n-1], P[n-1] + 2*P[n]}               # p + 2r
assert all(r in forms for r in rec[1:19]) and k not in forms
print("a(20) =", k, "= 3 *", P[33], "; sin(k)^k = -exp(-", mp.nstr(mpf(F(k).a), 8), ")")
print("VERIFIED")
