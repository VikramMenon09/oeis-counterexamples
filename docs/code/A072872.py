# Conjecture (OEIS A072872): a(n) = least k >= 1 with n | 2^k - k satisfies a(n) < prime(n) for n > 47.
DATA = [1,2,4,4,3,4,11,8,5,14,7,4,10,16,16,16,30,16,30,16,11,58,75,16,34,10,
        5,16,6,16,8,32,58,30,16,16,58,30,10,16,33,16,54,92,16,118,224,16,36,
        34,59,16,36,34,63,16,130,6,64,16,43,8,16,64,16,58,210,84,118,16,43,16,32]

def a(n):                                   # method 1: direct search
    k, p = 1, 2 % n                         # p = 2^k mod n
    while p != k % n:
        k += 1
        p = 2*p % n
    return k

def nth_prime(m):                           # sieve of Eratosthenes
    N = 2*m*20
    s = bytearray([1])*(N + 1); s[0] = s[1] = 0
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = bytes(len(range(i*i, N + 1, i)))
    c = 0
    for i in range(N + 1):
        c += s[i]
        if c == m:
            return i

def order(b, q):
    e, x = 1, b % q
    while x != 1:
        x = x*b % q; e += 1
    return e

def a_crt(n, primes):                       # method 2: n = 2*q1*...*qr squarefree, CRT
    from math import lcm, prod
    L = lcm(2, *[order(2, q) for q in primes])
    Q = prod(primes)
    best = None
    for r in range(0, L, 2):                # k even, k == r (mod L)
        k = r
        while any((k - pow(2, r, q)) % q for q in primes):
            k += L                          # step through k == r (mod L), at most Q steps
        k = k or L*Q                        # k = 0 is not allowed
        best = k if best is None else min(best, k)
    return best

assert [a(n) for n in range(1, len(DATA) + 1)] == DATA
assert all(a(n) < nth_prime(n) for n in range(48, 1001))   # the range of the b-file

n = 6298
assert n == 2*47*67
k, P = a(n), nth_prime(n)
print("a(6298) =", k, "  prime(6298) =", P)
assert k == 77742 and P == 62753 and k > P
assert (pow(2, k, n) - k) % n == 0
assert a_crt(n, [47, 67]) == k
assert order(2, 47) == 23 and order(2, 67) == 66
assert k % 1518 == 324 and pow(2, 324, 47) == k % 47 == 4 and pow(2, 324, 67) == k % 67 == 22
print("VERIFIED")
