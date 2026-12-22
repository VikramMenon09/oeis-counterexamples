# Conjecture (OEIS A087372): a(n) = least k >= 1 with 3^k + 2n prime (0 if none) is bounded.
DATA = [1,1,0,1,1,0,1,1,0,1,2,0,1,1,0,2,1,0,1,1,0,1,3,0,1,2,0,1,1,0,2,1,0,1,
        1,0,2,1,0,1,3,0,1,2,0,2,1,0,1,1,0,1,1,0,1,3,0,4,2,0,2,1,0,1,2,0,1,1]
B = [2,3,5,7,11,13,17,19,23,29,31,37]

def is_prime(n):                    # deterministic Miller-Rabin for n < 3.3 * 10^24
    if n < 2: return False
    for q in B:
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in B:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1: break
        else: return False
    return True

def a(n, kmax=400):
    if n % 3 == 0: return 0         # 3 divides 3^k + 2n > 3
    return next(k for k in range(1, kmax) if is_prime(3**k + 2*n))

assert [a(n) for n in range(1, len(DATA) + 1)] == DATA

def construct(K):
    """n with a(n) = K+1 exactly: q_k | 3^k + 2n for k <= K and 3^(K+1) + 2n prime."""
    x, M, k, used, cert = 1, 3, 1, {2, 3}, []      # x = 2n mod M, starting with 2n == 1 (mod 3)
    q = 5
    while k <= K:
        while q in used or not is_prime(q) or pow(3, K + 1 - k, q) == 1: q += 1
        r = (-3**k) % q
        x += M*((r - x)*pow(M, -1, q) % q); M *= q
        used.add(q); cert.append((k, q)); k += 1; q = 5
    if x % 2: x += M                               # 2n must be even
    M *= 2
    while not is_prime(3**(K + 1) + x): x += M
    return x//2, cert

for K in range(1, 13):
    n, cert = construct(K)
    assert 3**(K + 1) + 2*n < 3*10**24
    for k, q in cert:
        assert (3**k + 2*n) % q == 0 and 3**k + 2*n > q
    assert is_prime(3**(K + 1) + 2*n) and a(n) == K + 1
    print("K =", K, " n =", n, " a(n) =", a(n))

rec, best = [], 0                                  # records, by direct search
for n in range(1, 40001):
    v = 0
    if n % 3:
        v = next((k for k in range(1, 45) if is_prime(3**k + 2*n)), None)
        if v is None: continue
    if v > best: best = v; rec.append((n, v))
print("records:", rec)
print("VERIFIED")
