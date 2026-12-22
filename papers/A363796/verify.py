# OEIS A363796: a(n) = least prime p with p^n + 2n prime, or -1.  Israel (2023): if
# n = (q^2-1)/2 + k(q^2-q) (q odd prime, k >= 0) only p = q can work; conjecture: these are the
# only n with a(n) = -1.  We show a(320000) = -1 although 320000 has no such form.
from sympy import isprime, nextprime, primerange, symbols, expand
DATA = [3,3,5,3,13,31,5,3,71,3,1279,-1,641,3,11,-1,3,5,317,2477,191,-1,2473,-1,59,31,5,-1,3061,907,
        401,-1,353,3,1153,431,113,1949,7,-1,7027,1063,23,2239,1109,-1,2887,41,251,953,2543,-1,367,
        607,59,1627,43,-1,67,-1,5,307,257,-1,1483,-1,353]
def qforms(n):                                # odd primes q with n = (q^2-1)/2 + k(q^2-q), k >= 0
    return [q for q in primerange(3, 2*n) if q*q - 1 <= 2*n and (n - (q*q - 1)//2) % (q*q - q) == 0]
for n, v in enumerate(DATA, 1):               # reproduce the listed terms
    Q = qforms(n)
    if Q:
        q = Q[0]; assert v == (q if isprime(q**n + 2*n) else -1)
    else:
        p = 2
        while not isprime(p**n + 2*n): p = nextprime(p)
        assert v == p

n, Y = 320000, 20
assert 2*n == 4*Y**4 and n % 4 == 0
# Method 1: Sophie Germain, X^4 + 4Y^4 = (X^2+2XY+2Y^2)(X^2-2XY+2Y^2) with X = p^(n/4);
# the smaller factor is (X-Y)^2 + Y^2 >= 400 > 1, so p^n + 2n is composite for every p.
X = symbols("X")
assert expand((X**2 + 2*X*Y + 2*Y**2)*(X**2 - 2*X*Y + 2*Y**2)) == X**4 + 4*Y**4
for p in (2, 3, 5, 7):                        # the identity on actual numbers (up to 900k bits)
    x = p**(n//4); N = p**n + 2*n; f = x*x - 2*x*Y + 2*Y*Y
    assert N % f == 0 and 1 < f < N
# Method 2: n is not of the form of Israel.  (a) by the formula; (b) directly: no odd prime q divides
# p^n + 2n for all p not divisible by q (q-form <=> (q-1) | n and q | 2n+1).
assert qforms(n) == []
for q in primerange(3, 2*n + 2):
    if q*q - 1 > 2*n: break
    assert any((pow(r, n, q) + 2*n) % q for r in range(1, q))
assert all(not ((n % (q - 1) == 0) and (2*n + 1) % q == 0) for q in primerange(3, 10**4))
# 320000 is the least n where a factorisation x^d + y^d (d odd prime, d | n, 2n = y^d) or the
# Sophie Germain identity (2n = 4Y^4, 4 | n) applies and n is not of the form of Israel
fam = sorted({4*s**3 for s in range(3, 60, 3)} | {16*s**5 for s in range(5, 10, 5)} |
             {32*t**4 for t in range(1, 11)})
assert [m for m in fam if m <= n and not qforms(m)] == [n]
print("a(320000) = -1, and 320000 is not of the form (q^2-1)/2 + k(q^2-q)")
print("VERIFIED")
