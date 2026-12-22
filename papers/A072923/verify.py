# OEIS A072923: a(n) = #{1 <= k <= n : floor((1+1/k)^n) is prime}.
# Conjecture (Cloitre 2002): a(n) asymptotic to C*n with C = 0.47...  The paper proves
# a(n)/n -> C0 = 1 - 1/log 3 + sum_{p >= 3} (1/log p - 1/log(p+1)); here we
# certify C0 < 0.4625 < 0.47 and reproduce the data two ways.
import gmpy2, sympy
from math import log
from mpmath import iv

DATA = [1,1,2,3,3,5,5,4,6,5,8,5,7,6,7,7,10,8,9,8,11,12,10,12,14,10,15,13,13,
        17,16,16,17,14,18,18,17,22,18,22,16,21,23,20,20,24,22,24,26,23,23,26,
        25,26,25,28,25,31,29,26,31,27,28,31,32,31,37,32,29,32,34,31,35,34,32]

def val(n, k): return (k + 1)**n // k**n          # floor((1+1/k)^n), exact

def a1(n):                                          # method 1: every k
    return sum(1 for k in range(1, n + 1) if gmpy2.is_prime(val(n, k)))

def a2(n):                                          # method 2: blocks of equal value
    total, k = 0, n
    while k >= 1:
        v = val(n, k); lo, hi = 1, k                # val is nonincreasing in k
        while lo < hi:                              # least j with val(n, j) == v
            mid = (lo + hi) // 2
            if val(n, mid) == v: hi = mid
            else: lo = mid + 1
        if sympy.isprime(v): total += k - lo + 1
        k = lo - 1
    return total

assert [a1(n) for n in range(1, 76)] == DATA == [a2(n) for n in range(1, 76)]
for n in (500, 2000):
    assert a1(n) == a2(n)
    print(n, a1(n))

# Certified bound for C0: exact interval sum over primes below X, plus tail.
iv.dps = 30
X = 10**5
s = 1 - 1/iv.log(3)
for p in sympy.primerange(3, X):
    s += 1/iv.log(p) - 1/iv.log(p + 1)
L = iv.log(X)
tail = iv.mpf("1.25506") * (1/(2*L**2) + 2/(3*L**3))   # Rosser-Schoenfeld bound
print("C0 in", s.a, (s + tail).b)
assert (s + tail).b < iv.mpf("0.4625") and s.a > iv.mpf("0.457")
print("VERIFIED")
