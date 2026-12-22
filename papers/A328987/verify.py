# A328987: A[n], B[n] = two smallest unused integers, C[n] = n + A[n] + B[n]; test the conjectured recurrence
from math import isqrt

DATA = [3, 10, 15, 20, 27, 32, 39, 44, 51, 56, 61, 68, 73, 80, 85, 90, 97, 102, 109, 114,
        119, 126, 131, 138, 143, 150, 155, 160, 167, 172, 179, 184, 189, 196, 201, 208, 213, 220, 225, 230,
        237, 242, 249, 254, 259, 266, 271, 278, 283, 290, 295, 300, 307, 312, 319]
CONJ = [3, 7, 5, 5, 7, 5, 7, 5, 7, 5, 5, 7, 2, 0, 0, 0, 0, 0, 0, 0, -2, 2]
N = 200000


def greedy(count):
    used, m, out = bytearray(6 * count + 100), 1, []
    used[0] = 1
    for n in range(count):
        ab = []
        while len(ab) < 2:
            if not used[m]:
                used[m] = 1
                ab.append(m)
            m += 1
        c = n + ab[0] + ab[1]
        assert not used[c]
        used[c] = 1
        out.append((ab[0], ab[1], c))
    return out


def gf(count):
    # expand CONJ(x) / (1 - x - x^12 + x^13)
    c = []
    for n in range(count):
        v = CONJ[n] if n < len(CONJ) else 0
        for k, s in ((1, 1), (12, 1), (13, -1)):
            if n >= k:
                v += s * c[n - k]
        c.append(v)
    return c


# method A: the definition
T = greedy(N)
C = [t[2] for t in T]
assert C[:55] == DATA

# method B: closed form in integers, A[n] = n + 1 + floor(sqrt(2n(n+1)))
for n, (a, b, c) in enumerate(T):
    r = isqrt(2 * n * (n + 1))
    assert (a, b, c) == (n + 1 + r, n + 2 + r, 3 * n + 3 + 2 * r)
print("definition and closed form agree for n <", N)

G = gf(N)
first = next(n for n in range(N) if C[n] != G[n])
bad = [n for n in range(22, N) if C[n] != C[n - 1] + C[n - 12] - C[n - 13]]
print("generating function first fails at n =", first, "value", C[first], "predicted", G[first])
print("recurrence first fails at n =", bad[0], "; failures below", N, ":", len(bad))
print("used:", C[60], C[49], C[48], "; triple at 61:", T[61])
assert first == bad[0] == 61 and C[61] == 358 and G[61] == 360
assert (C[60], C[49], C[48]) == (353, 290, 283)

# the slope: a(n) - 35n/6 drifts to minus infinity
n = N - 1
print("6*a(n) - 35*n at n =", n, "is", 6 * C[n] - 35 * n)
assert 6 * C[n] - 35 * n < -5000
print("VERIFIED")
