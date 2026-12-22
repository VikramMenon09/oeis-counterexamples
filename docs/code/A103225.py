# Counterexample to the conjecture of McEachen in OEIS A103225: a(n) < Pi*n^2, where
# a(n) = number of Gaussian integers z with |z| < n and gcd(n, z) = 1.
from math import isqrt
import numpy as np
DATA = [1, 4, 24, 24, 44, 48, 144, 96, 224, 96, 372, 192, 444, 304, 404, 392, 792, 448, 1124, 408, 1200,
        752, 1648, 808, 1240, 896, 2036, 1200, 2440, 800, 2996, 1600, 3008, 1592, 2404, 1808, 4056, 2256,
        3616, 1600, 4992, 2400, 5784, 3008, 3604, 3304, 6916, 3224, 7376]
def totient_disc(n):
    # definition: gcd(n, z) = 1 iff no Gaussian prime divides both; test by Euclid in Z[i]
    def coprime(a, b):
        while b != (0, 0):
            q = b[0]**2 + b[1]**2
            u, v = a[0]*b[0] + a[1]*b[1], a[1]*b[0] - a[0]*b[1]
            u, v = (2*u + q) // (2*q), (2*v + q) // (2*q)
            a, b = b, (a[0] - u*b[0] + v*b[1], a[1] - u*b[1] - v*b[0])
        return a[0]**2 + a[1]**2 == 1
    return sum(coprime((n, 0), (x, y)) for x in range(1-n, n) for y in range(1-n, n) if x*x + y*y < n*n)
assert [totient_disc(n) for n in range(1, 31)] == DATA[:30]

N = 6203
assert N % 4 == 3 and all(N % d for d in range(2, isqrt(N) + 1))   # Gaussian prime
# Method 1: count the open disc row by row, remove z = 0
rows = sum(2*isqrt(N*N - 1 - x*x) + 1 for x in range(1-N, N))
# Method 2: Jacobi two-square theorem, sum of r_2(m) for m < N^2
R = N*N - 1
m = np.arange(0, R // 4 + 1, dtype=np.int64)
jac = 1 + 4*int((R // (4*m + 1) - R // (4*m + 3)).sum())
assert rows == jac == 120879729
# Pi < 3.1415926536
assert (rows - 1) * 10**10 > 31415926536 * N * N
print("a(6203) =", rows - 1, "> Pi*6203^2 =", 3.141592653589793 * N * N)

# First failure: G[k] = number of z with |z|^2 <= k. If n is not a prime 3 mod 4 it has a
# Gaussian prime divisor of norm q, so a(n) <= G(n^2-1) - G((n^2-1)//q).
G = np.zeros(N*N, dtype=np.int32)
for x in range(N):
    y = np.arange(0, isqrt(N*N - 1 - x*x) + 1, dtype=np.int64)
    w = np.full(len(y), 4 if x else 2, dtype=np.int32); w[0] //= 2
    G[x*x + y*y] += w
G = np.cumsum(G, dtype=np.int64)
assert G[-1] == rows
for n in range(1, N):
    p = next((d for d in range(2, isqrt(n) + 1) if n % d == 0), n)
    if n == 1: bound = 1
    elif p % 4 == 3 and p == n: bound = int(G[n*n-1]) - 1
    else: bound = int(G[n*n-1] - G[(n*n-1) // (p*p if p % 4 == 3 else p)])
    assert bound * 10**10 < 31415926535 * n * n, n
    if n <= len(DATA): assert DATA[n-1] <= bound
print("no failure for n < 6203")
print("VERIFIED")
