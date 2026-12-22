# OEIS A196226: even m with sigma(m) mod m = 3 + m/2.  Layman (2011) conjectured, for terms m:
#  (1) m>=14: sigma_2(m) = 5+m/2,  (2) m>=22: sigma_3(m) = 9+m/2,  (3) m>=38: sigma_4(m) = 17+m/2  (mod m).
# All three fail at m = 690, the smallest counterexample.  Exact integer arithmetic only.
from sympy import factorint
DATA = [8,10,14,22,26,34,38,46,58,62,74,82,86,94,106,118,122,134,142,146,158,166,178,194,202,206,
        214,218,226,254,262,274,278,298,302,314,326,334,346,358,362,382,386,394,398,422,446,454,458,
        466,478,482,502,514]
THRESH = {2: 14, 3: 22, 4: 38}

def sig_formula(k, m):                       # method 1: multiplicativity
    r = 1
    for p, e in factorint(m).items():
        r *= (p**(k*(e + 1)) - 1)//(p**k - 1)
    return r
def sig_brute(k, m):                         # method 2: add up all divisors
    return sum(d**k for d in range(1, m + 1) if m % d == 0)

N = 2000
terms = [m for m in range(2, N + 1, 2) if sig_brute(1, m) % m == 3 + m//2]
assert terms[:len(DATA)] == DATA and 690 in terms
for m in terms:
    assert sig_formula(1, m) == sig_brute(1, m)

m = 690
assert factorint(m) == {2: 1, 3: 1, 5: 1, 23: 1}
assert sig_formula(1, m) == sig_brute(1, m) == 1728 and 1728 % 690 == 348 == 3 + 345
for k, pred, got in [(2, 5 + 345, 380), (3, 9 + 345, 426), (4, 17 + 345, 668)]:
    s1, s2 = sig_formula(k, m), sig_brute(k, m)
    assert s1 == s2 and s1 % m == got != pred
    print("sigma_%d(690) = %d = %d (mod 690), conjecture predicts %d" % (k, s1, got, pred))

# 690 is the smallest counterexample: every smaller term >= 14 has the form 2p (where the
# conjectures hold by (1+2^k)(1+p^k) = 2^k+1+p mod 2p), and direct checks agree
for m in terms:
    for k, t in THRESH.items():
        ok = sig_brute(k, m) % m == (2**k + 1 + m//2) % m
        if m < 690 and m >= t:
            assert ok
            f = factorint(m); assert len(f) == 2 and f[2] == 1 and max(f.values()) == 1
        if m == 690:
            assert not ok
print("terms up to", N, ":", len(terms), "; counterexamples among them:",
      [m for m in terms if m >= 14 and sig_formula(2, m) % m != 5 + m//2])
print("VERIFIED")
