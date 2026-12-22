# OEIS A057368: a(n) = number of Gaussian primes n+bi with 0 <= b <= n.
# Noe (2007) conjectured pi(n) >= a(n) >= pi(n)/5 for n > 1.  False: a(512720) > pi(512720).
DATA = [1,1,2,1,2,2,2,3,1,4,3,1,4,3,3,3,4,3,5,6,2,4,6,3,7,6,4,4,4,4,8,6,5,6,8,5,6,7,3,9,
        5,5,9,8,7,9,7,7,10,8,6,9,10,5,8,8,6,10,12,8,11,10,6,9,15,5,11,11,4,11,14,6,12,10,12,
        11,9,8,12,19,10,15,10,8,19,11,8,11,14,15,13]
N = 512720

def prime_flags(L):
    s = bytearray([1]) * (L + 1); s[0] = s[1] = 0
    for i in range(2, int(L ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, L + 1, i)))
    return s

def extra(n, isp):  # n+0i is a Gaussian prime iff n is a prime = 3 mod 4
    return int(isp(n) and n % 4 == 3)

# Method 1: sieve the values n^2+b^2 (1 <= b <= n) by every prime p <= sqrt(2)*n.
def a_sieve(n, P):
    ok = bytearray([1]) * (n + 1); ok[0] = 0
    for p in P:
        if p * p > 2 * n * n: break
        if p == 2: roots = [n % 2]
        elif n % p == 0: roots = [0]
        elif p % 4 == 3: continue
        else:
            g = 2
            while pow(g, (p - 1) // 2, p) != p - 1: g += 1
            r = n * pow(g, (p - 1) // 4, p) % p; roots = [r, p - r]
        for r in roots:
            for b in range(r, n + 1, p):
                if n * n + b * b != p: ok[b] = 0
    return sum(ok) + extra(n, lambda m: m in Pset)

# Method 2: deterministic Miller-Rabin on each n^2+b^2 (valid below 3.4e14).
def is_prime(m):
    if m < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17):
        if m % p == 0: return m == p
    d, s = m - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, m)
        if x in (1, m - 1): continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1: break
        else: return False
    return True
def a_mr(n):
    return sum(1 for b in range(1, n + 1) if is_prime(n * n + b * b)) + extra(n, is_prime)

flags = prime_flags(2 * N); P = [i for i in range(2 * N) if flags[i]]; Pset = set(P)
pi = [0] * (N + 1)
for i in range(1, N + 1): pi[i] = pi[i - 1] + flags[i]
assert [a_sieve(n, P) for n in range(1, len(DATA) + 1)] == DATA
assert [a_mr(n) for n in range(1, len(DATA) + 1)] == DATA
assert N == 2**4 * 5 * 13 * 17 * 29 and 2 * N * N < 3 * 10**14
a1, a2 = a_sieve(N, P), a_mr(N)
assert a1 == a2 and a1 > pi[N], (a1, a2, pi[N])
print("a(%d) = %d > pi(%d) = %d" % (N, a1, N, pi[N]))
print("VERIFIED")
