# OEIS A001566: a(0)=3, a(n)=a(n-1)^2-2 = Lucas(2^(n+1)).
# McGarvey (2004): for n>=1, a(n) = 40c+7, c = 0,1,55,121771,...; conjecture: every c is squarefree.
# We show 19^2 | c(10) (and 5^2 | c(11)). Exact integer arithmetic only.
DATA = [3, 7, 47, 2207, 4870847, 23725150497407, 562882766124611619513723647,
        316837008400094222150776738483768236006420971486980607]

a = [3]
for n in range(1, 13):
    a.append(a[-1]**2 - 2)
assert a[:len(DATA)] == DATA
assert all(x % 40 == 7 for x in a[1:])
c = [None] + [(x - 7)//40 for x in a[1:]]
assert c[1:5] == [0, 1, 55, 121771]          # the values listed in the comment

# Method 1: the big integers themselves
v = c[10]
print("c(10) has", len(str(v)), "digits")
assert v % 19**2 == 0 and v % 19**3 != 0     # 19^2 exactly divides c(10)
assert c[11] % 25 == 0 and a[11] % 1000 == 7  # and 5^2 | c(11): a(11) ends in 007

# Method 2: independent route via Lucas numbers, L(m) = 2F(m+1) - F(m),
# with F computed by fast doubling modulo M (never forming a(n) itself)
def fib(m, M):                                # (F(m), F(m+1)) mod M
    if m == 0:
        return 0, 1
    f, g = fib(m//2, M)
    d = f*(2*g - f) % M
    e = (f*f + g*g) % M
    return (e, (d + e) % M) if m % 2 else (d, e)
def lucas(m, M):
    f, g = fib(m, M)
    return (2*g - f) % M
for n in range(8):                            # the routes agree on the listed terms
    assert lucas(2**(n + 1), 10**60) == DATA[n] % 10**60
assert lucas(2**11, 40*19**2) == 7            # a(10) = 7 mod 40*19^2
assert lucas(2**11, 40*19**3) != 7
assert lucas(2**12, 1000) == 7                # a(11) = 7 mod 1000

# Periodicity: a(n) mod 14440 has period 9 from n = 1, so 19^2 | c(n) for n = 1 (mod 9)
M, x, hits = 40*361, 3, []
for n in range(1, 200):
    x = (x*x - 2) % M
    if x == 7: hits.append(n)
assert hits == list(range(1, 200, 9))
# no square of a prime below 10^4 divides c(2), ..., c(9)
from sympy import primerange
for p in primerange(2, 10**4):
    assert all(c[n] % (p*p) for n in range(2, 10))
print("VERIFIED")
