# Counterexample to the conjecture of McEachen in OEIS A175625: every prime p in the sequence
# (i.e. 2^(p-3) = 1 mod (p-1)/2, p > 3) has p-1 squarefree (A039787).
from math import gcd, isqrt
DATA = [7, 11, 23, 31, 47, 59, 83, 107, 167, 179, 227, 263, 347, 359, 383, 467, 479, 503, 563, 587, 683,
        719, 839, 863, 887, 983, 1019, 1123, 1187, 1283, 1291, 1307, 1319, 1367, 1439, 1487, 1523, 1619,
        1823, 1907, 2027, 2039, 2063, 2099, 2207, 2447, 2459, 2543]
def isprime(n): return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
def member(k): return gcd(k, 6) == 1 and pow(2, k-1, k) == 1 and pow(2, k-3, (k-1)//2) == 1 % ((k-1)//2)
assert [k for k in range(5, DATA[-1] + 1) if member(k)] == DATA

p = 106106334883
m = (p - 1) // 2
assert m == 3 * 113 * 131 * 1093**2 and p - 1 == 2 * m
assert isprime(p)                      # trial division to 325739
assert member(p) and (p - 1) % 1093**2 == 0
print("p =", p, "is a prime term and 1093^2 divides p-1")

# Independent check: 4^(m-1) = 1 modulo each prime-power factor, via orders found by hand
def order(a, q):
    x, k = a % q, 1
    while x != 1: x = x * a % q; k += 1
    return k
orders = [order(4, q) for q in (3, 113, 131, 1093**2)]
assert orders == [1, 14, 65, 182] and all((m - 1) % o == 0 for o in orders)

# Smallest one: a square r^2 | m needs 4^(r-1) = 1 mod r^2, so r = 1093 or 3511 below sqrt(m)
R = isqrt(m)
wief = [r for r in range(3, R + 1, 2) if pow(4, r-1, r*r) == 1 and isprime(r)]
assert wief == [1093, 3511]
found = sorted(2*r*r*k + 1 for r in wief for k in range(1, m // (r*r) + 1, 2)
               if pow(4, r*r*k - 1, r*r*k) == 1 and isprime(2*r*r*k + 1))
assert found == [p]
print("smallest counterexample")
print("VERIFIED")
