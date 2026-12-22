# OEIS A088276: for the n-th odd r not divisible by 5, the least k with 10^k > r and 10^k + r prime
# (0 if none).  Murthy (2003): (1) the only 0 entries are for r = 2 (mod 3); (2) for r != 2 (mod 3)
# there are infinitely many primes 10^k + r.  Both fail for r = 9351 = 0 (mod 3): a covering set.
import gmpy2
DATA = [1,1,1,1,0,2,0,3,3,0,2,0,2,3,2,2,0,5,0,2,2,0,2,0,3,2,2,3,0,2,0,2,2,0,3,0,2,2,2,2,0,3,0,3,
        4,0,3,0,6,3,8,3,0,4,0,4,4,0,10,0,3,3,23,4,0,3,0,4,3,0,4,0,3,5,3,5,0,3,0,6,3,0,5,0,4,3,3,
        633,0,3,0,3,3,0,3,0,9,4,4,3,0,4,0]
odd = [x for x in range(1, 10**4, 2) if x % 5]
def a(r, K=700):                              # probable primes (BPSW + Miller-Rabin)
    if r % 3 == 2: return 0                   # 10^k + r = 1 + 2 = 0 (mod 3)
    k = len(str(r)) - 1
    while 10**k <= r: k += 1
    while k < K:
        if gmpy2.is_prime(10**k + r, 25): return k
        k += 1
    return None
assert [a(r) for r in odd[:len(DATA)]] == DATA

r = 9351
assert r == odd[3740] and r % 3 == 0         # index n = 3740 (offset 0), r = 0 (mod 3)
# Method 1: covering by residues of k mod 6, using 10 = -1 (mod 11), 10^3 = 1 (mod 37),
# 10^6 = 1 (mod 7) and 10^6 = 1 (mod 13)
cover = {0: 7, 1: 11, 2: 13, 3: 11, 4: 37, 5: 11}
for c, p in cover.items():
    assert pow(10, 6, p) == 1 and (pow(10, c, p) + r) % p == 0
# so p | 10^k + r for every k = c (mod 6), and 10^k + r > 9351 > 37 >= p: never prime
# Method 2: direct big-integer check for k = 0..3000
for k in range(3001):
    N = 10**k + r
    assert any(N % p == 0 and N > p for p in (7, 11, 13, 37))
    assert not gmpy2.is_prime(N)
print("10^k + 9351 is composite for every k >= 0, although 9351 = 0 (mod 3)")
print("VERIFIED")
