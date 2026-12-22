# Conjecture (OEIS A114782): there is no prime 10^k + p (k >= number of digits of p)
# if and only if p == 2 (mod 3).
DATA = [0,13,0,17,0,113,0,1019,0,0,131,137,0,100043,0,0,0,1061,167,0,173,179,
        0,0,197,0,1103,0,1109,0,100000127,0,0,10139,0,1151]
SMALL = [2,3,5,7,11,13,17,19,23,29,31,37]

def is_prime(n):                    # deterministic Miller-Rabin for n < 3.3 * 10^24
    if n < 2: return False
    for q in SMALL:
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in SMALL:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1: break
        else: return False
    return True

primes = [p for p in range(2, 200) if is_prime(p)]
for p, value in zip(primes, DATA):
    if p % 3 == 2:
        assert value == 0
    else:
        k = len(str(p))
        while not is_prime(10**k + p): k += 1
        assert 10**k + p == value

p = 58905109
d = 2                               # p is prime, by trial division
while d*d <= p:
    assert p % d
    d += 1
assert p % 3 == 1
# method 1: covering congruences
cover = [(2, 0, 11), (4, 1, 101), (8, 3, 73), (8, 7, 137)]   # k == r (mod m) => q | 10^k + p
for m, r, q in cover:
    assert pow(10, m, q) == 1 and (pow(10, r, q) + p) % q == 0
assert all(any(k % m == r for m, r, q in cover) for k in range(8))
# method 2: direct division for k = 8..2000
for k in range(8, 2001):
    N = 10**k + p
    q = next(q for m, r, q in cover if k % m == r)
    assert N % q == 0 and N > q
# method 3: Fermat test, independent of the covering
for k in range(8, 120):
    N = 10**k + p
    assert pow(2, N - 1, N) != 1
print("VERIFIED")
