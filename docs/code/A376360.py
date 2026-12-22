# Conjecture (OEIS A376360): the gaps a(n+1)-a(n) are exactly {4,...,11,13};
# a(n) runs through the k whose greedy representation by squares (A007961) ends in 3.
from math import isqrt

DATA = [3,7,12,19,23,28,32,39,43,48,52,56,61,67,71,76,84,88,93,103,107,112,
        119,124,128,133,140,147,151,156,163,167,172,176,181,188,192,199,203,
        208,215,219,224,228,232,237,244,248,253,259,263,268,275,279,284,288]
K = 340000

def last_digit_greedy(k):        # subtract the largest square until below 4
    while k >= 4:
        k -= isqrt(k) ** 2
    return k

def last_digits_table(K):        # last(k) = last(k - s^2), s = floor(sqrt k), no sqrt calls
    last, s = [0] * (K + 1), 1
    for k in range(1, K + 1):
        while (s + 1) * (s + 1) <= k:
            s += 1
        last[k] = k if k < 4 else last[k - s * s]
    return last

def digits(k):                   # full greedy digit string, place values j^2
    out = []
    for j in range(isqrt(k), 0, -1):
        out.append(k // (j * j)); k %= j * j
    return out

tab = last_digits_table(K)
assert all(tab[k] == last_digit_greedy(k) for k in range(1, K + 1))
a = [k for k in range(1, K + 1) if tab[k] == 3]
assert a[:len(DATA)] == DATA
gaps = [a[i + 1] - a[i] for i in range(len(a) - 1)]
n = gaps.index(12) + 1                     # 1-based index with a(n+1)-a(n) = 12
print("first gap 12: n =", n, " a(n) =", a[n - 1], " a(n+1) =", a[n])
assert (n, a[n - 1], a[n]) == (65603, 336391, 336403)
assert set(gaps[:n - 1]) == set(range(4, 12)) | {13}
assert digits(336391)[-1] == 3 and digits(336403)[-1] == 3
assert all(digits(k)[-1] != 3 for k in range(336392, 336403))
print("VERIFIED")
