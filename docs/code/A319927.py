# Conjecture (OEIS A319927, Ianakiev 2018): for every term k and every p >= 0, the sum of
# p-th powers of the odd non-unitary divisors of k divides that of all non-unitary divisors.
from math import gcd

DATA = [9,18,25,27,45,49,50,54,63,75,81,90,98,99,117,121,125,126,135,147,150,
        153,162,169,171,175,189,198,207,225,234,242,243,245,250,261,270,275,279,
        289,294,297,306,315,325,333,338,342,343,350,351,361,363,369,375,378,
        387,405]

def nonunitary(k):                      # method 1: plain divisor enumeration
    return [d for d in range(1, k + 1) if k % d == 0 and gcd(d, k // d) > 1]

def sums_brute(k, p):
    nu = nonunitary(k)
    return sum(d**p for d in nu), sum(d**p for d in nu if d % 2)

def factor(k):
    f, q = {}, 2
    while q * q <= k:
        while k % q == 0:
            f[q] = f.get(q, 0) + 1; k //= q
        q += 1
    if k > 1: f[k] = f.get(k, 0) + 1
    return f

def sums_formula(k, p):                 # method 2: sigma_p minus unitary sigma_p
    f = factor(k)
    def nu_sum(items):
        s = u = 1
        for q, e in items:
            s *= sum(q**(p*i) for i in range(e + 1)); u *= 1 + q**(p*e)
        return s - u
    return nu_sum(f.items()), nu_sum([(q, e) for q, e in f.items() if q > 2])

def is_term(k):                         # definition of A319927 (p = 2)
    a, b = sums_formula(k, 2)
    return b > 0 and a % b == 0

terms = [k for k in range(1, 9217) if is_term(k)]
assert terms[:len(DATA)] == DATA
assert [k for k in range(1, 3000) if (lambda s: s[1] > 0 and s[0] % s[1] == 0)(sums_brute(k, 2))] \
       == [k for k in terms if k < 3000]
k = 9216                                # = 2^10 * 3^2
assert terms[-1] == k and len(terms) == 1305 and all(t % 4 for t in terms[:-1])
for p in range(0, 7):
    assert sums_brute(k, p) == sums_formula(k, p)
S1, O1 = sums_formula(k, 1)
print("a(1305) =", k, " p=1: nonunitary sum", S1, " odd nonunitary sum", O1, " remainder", S1 % O1)
assert (S1, O1) == (16361, 3) and S1 % O1 == 2
S2, O2 = sums_formula(k, 2)
assert (S2, O2) == (41243877, 9) and S2 % O2 == 0
# every earlier term satisfies the claim for p = 0..12 (they are all proved below 4 | k)
for t in terms[:-1]:
    for p in range(13):
        a, b = sums_formula(t, p)
        assert a % b == 0
print("failing p <= 20 at k = 9216:", [p for p in range(21) if sums_formula(k, p)[0] % sums_formula(k, p)[1]])
print("VERIFIED")
