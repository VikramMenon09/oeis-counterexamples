# Verify a counterexample to the conjecture in OEIS A214074.
# a(n) = least m > 0 such that gcd(2^n - m, 3^n - m) = 1.
# Conjecture (Kimberling 2012): a(n) = 3 iff n = 330k - 209, i.e. n == 121 (mod 330).
import time
from math import gcd

t0 = time.time()
DATA = [1,1,1,2,1,2,1,2,1,2,2,2,1,1,1,2,1,2,1,2,1,2,2,2,1,1,1,2,1,2,1,2,2,1,
        2,2,1,1,1,2,1,2,2,2,1,2,1,2,1,2,1,2,1,2,2,2,1,2,1,2,1,1,1,2,1,2,1,2,
        2,2,1,2,1,1,2,2,2,2,1,2,1,2,2,2,1,2,1,2,1,2,1,2,1,1,2,2,1,1,2]

def a(n):
    x, y, m = 2**n, 3**n, 1
    while gcd(x - m, y - m) != 1:
        m += 1
    return m

# 1. The definition reproduces the listed terms, and the conjecture holds there.
assert [a(n) for n in range(1, len(DATA) + 1)] == DATA
for n in range(1, 2001):
    assert (a(n) == 3) == (n % 330 == 121)

# 2. The counterexample n = 1186095 = 3*5*107*739.
n = 1186095
assert n == 3 * 5 * 107 * 739 and n % 330 == 75      # not of the form 330k - 209
p, q = 88681, 1210483
assert all(p % d for d in range(2, 298)) and all(q % d for d in range(2, 1101))  # both prime
# m = 1 fails: p divides 2^n - 1 and 3^n - 1 (2 and 3 have order 11085 mod p, and 11085 | n).
assert pow(2, 11085, p) == 1 and pow(3, 11085, p) == 1 and n % 11085 == 0
assert pow(2, n, p) == 1 and pow(3, n, p) == 1
# m = 2 fails: q divides 2^n - 2 and 3^n - 2.
assert pow(2, 182, q) == 1 and n % 182 == 1 and n % 403494 == 379107
assert pow(2, n, q) == 2 and pow(3, n, q) == 2
# m = 3 succeeds: 2^n - 3 and 3^n - 3 are coprime (a gcd of two numbers with
# about 1.19 and 1.88 million bits; the built-in big-integer gcd of Python, a few seconds).
x, y = 2**n, 3**n
assert gcd(x - 1, y - 1) == p
assert gcd(x - 2, y - 2) == q
assert gcd(x - 3, y - 3) == 1
print("a(1186095) = 3 although 1186095 = 75 (mod 330)")
print("time %.1f s" % (time.time() - t0))
print("VERIFIED")
