# OEIS A376359: positions n such that n, written greedily in the base whose
# place values are the squares 1,4,9,16,... (A007961), ends in the digit 2.
# Conjecture (Kimberling, 2024): the set of first differences is {3,...,10}.
# We show that 274332960 and 274332971 are consecutive terms (difference 11).
from math import isqrt
import numpy as np

DATA = [2,6,11,15,18,22,27,31,38,42,47,51,55,60,66,70,75,79,83,87,92,96,99,102,
        106,111,115,118,123,127,132,136,139,143,146,150,155,159,162,166,171,175,
        180,184,187,191,198,202,207,211,214,218,223,227,231,236,240]
A, B = 274332960, 274332971

def digits(n):                         # method 1: greedy expansion, top place first
    out, k = [], isqrt(n)
    while k >= 1:
        out.append(n // (k*k)); n %= k*k; k -= 1
    return out

def last(n): return digits(n)[-1]

assert all(max(digits(n)) <= 3 for n in range(1, 5000))   # decimal last digit = units digit
assert [n for n in range(1, 241) if last(n) == 2] == DATA
print("window:", [(n, last(n)) for n in range(A, B + 1)])
assert last(A) == 2 and last(B) == 2
assert all(last(n) != 2 for n in range(A + 1, B))

# method 2: the recursion L(n) = L(n - k^2) for k^2 <= n < (k+1)^2, k = isqrt(n).
# Here n - k^2 <= 2k, so a table of L on [0, 2K] suffices; blocks are streamed.
K = isqrt(B)
T = np.array([last(n) if n else 0 for n in range(2*K + 2)], dtype=np.uint8)
gaps, prev, idx = set(), 2, 1                 # first term is 2
for k in range(2, K + 1):
    lo, hi = k*k, min((k+1)**2, A + 1)
    blk = T[:hi - lo]                         # L on [k^2, hi)
    pos = np.flatnonzero(blk == 2) + lo
    pos = pos[pos > prev]
    if pos.size:
        gaps.add(int(pos[0] - prev)); gaps.update(np.unique(np.diff(pos)).tolist())
        prev = int(pos[-1]); idx += pos.size
    if hi == A + 1: break
assert prev == A and T[B - K*K] == 2 and not (T[A+1-K*K:B-K*K] == 2).any()
print("index of", A, "in the sequence:", idx, " gaps up to A:", sorted(gaps))
assert sorted(gaps) == list(range(3, 11)) and idx == 63874258
# the mechanism: below k^2 the greedy remainder is 2k-1-t (k = 16563)
k = 16563
assert k*k == A + 9 and all(last(k*k - t) == last(2*k - 1 - t) for t in range(1, 10))
print("VERIFIED")
