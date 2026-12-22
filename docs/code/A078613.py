# OEIS A078613: n with as many distinct prime factors 4k+1 as 4k+3.
# Conjecture (Cloitre 2003): a(n) ~ c*n with c around 4.  The paper proves the
# set has logarithmic density 0; here we reproduce the data, check the counts
# N(x) = #{n <= x in the sequence} quoted in the paper two ways, and check the
# two elementary inequalities the proof rests on.
from math import log
from sympy import factorint

DATA = [1,2,4,8,15,16,30,32,35,39,45,51,55,60,64,70,75,78,87,90,91,95,102,
        110,111,115,117,119,120,123,128,135,140,143,150,153,155,156,159,174,
        175,180,182,183,187,190,203,204,215,219,220,222,225,230,234,235,238,240]

def D(n):               # (#p = 1 mod 4) - (#p = 3 mod 4), distinct primes p | n
    return sum(1 if p % 4 == 1 else -1 for p in factorint(n) if p > 2)

assert [n for n in range(1, 241) if D(n) == 0] == DATA

X = 10**6               # second method: smallest-prime-factor sieve
spf = list(range(X + 1))
for i in range(2, int(X**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, X + 1, i):
            if spf[j] == j: spf[j] = i
Dv = [0]*(X + 1)
for n in range(2, X + 1):
    p = spf[n]; m = n // p
    Dv[n] = Dv[m] if m % p == 0 else Dv[m] + (0 if p == 2 else 1 if p % 4 == 1 else -1)
assert all(Dv[n] == D(n) for n in range(1, 20001))
N = {x: sum(1 for n in range(1, x + 1) if Dv[n] == 0) for x in (10**4, 10**5, 10**6)}
print(N)
assert N == {10**4: 2623, 10**5: 25032, 10**6: 242055}

# The two inequalities of the proof, at x = 10^6, j = 0, P = primes 1 mod 4 in [5, 1000].
P = [p for p in range(5, 1001) if spf[p] == p and p % 4 == 1]
S = sum(1/p for p in P)
omega = [0]*(X + 1)
for p in P:
    for m in range(p, X + 1, p): omega[m] += 1
lhs = sum(1/(p*n) for p in P for n in range(1, X//p + 1) if Dv[n] == 0 and n % p)
rhs = sum(omega[m]/m for m in range(1, X + 1) if Dv[m] == 1)
H = sum(1/m for m in range(1, X + 1))
c = sum((log(p) + 1)/p for p in P)
V = sum((omega[m] - S)**2/m for m in range(1, X + 1))
print(lhs, rhs, V, S*H + 2*S*c)
assert lhs <= rhs and V <= S*H + 2*S*c
print("VERIFIED")
