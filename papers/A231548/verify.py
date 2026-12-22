# OEIS A231548 (Krizek, 2013): "Conjecture: there are no numbers n such that
# antisigma(n) < antisigma(n-3)."  antisigma(n) = n(n+1)/2 - sigma(n), so the
# condition is sigma(n) - sigma(n-3) > 3n - 3.  Least counterexample: n = 332640.
DATA = [1680,2520,3360,3780,3960,4200,4680,5040,6300,6720,7560,7920,8820,
        9240,9360,10080,10800,10920,11340,11760,11880,12600,13440,13860,
        14040,15120,15840,15960,16380,16800,17280,17640,18480,18900,19800,
        20160,20520,21000,21420]
N = 332640

# Method 1: divisor-sum sieve.
sig = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        sig[m] += d
anti = lambda n: n * (n + 1) // 2 - sig[n]
assert [n for n in range(3, DATA[-1] + 1) if anti(n) < anti(n - 2)] == DATA
hits = [n for n in range(4, N + 1) if anti(n) < anti(n - 3)]
assert hits == [N], hits[:3]

# Method 2: sigma from the factorization (trial division), and antisigma by
# summing the non-divisors directly.
def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def sigma(n):
    s = 1
    for p, e in factor(n).items(): s *= (p**(e + 1) - 1) // (p - 1)
    return s
assert factor(N) == {2: 5, 3: 3, 5: 1, 7: 1, 11: 1}
assert factor(N - 3) == {3: 1, 110879: 1}
assert sigma(N) == 1451520 and sigma(N - 3) == 443520
assert sigma(N) - sigma(N - 3) == 3 * N - 3 + 10083
nd = lambda n: sum(k for k in range(1, n + 1) if n % k)
A, B = nd(N), nd(N - 3)
assert (A, B) == (55323399600, 55323409683) and A < B
print("antisigma(332640) =", A, "< antisigma(332637) =", B)
print("VERIFIED")
