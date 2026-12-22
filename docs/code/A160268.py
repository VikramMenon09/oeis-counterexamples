# OEIS A160268 (Shevelev, 2009): odd k with A006694((k-1)/2) < A006694((oddpart(3k+1)-1)/2),
# where A006694((m-1)/2) = number of cyclotomic cosets of 2 mod m, not counting {0}.
# Conjecture: if k is in the sequence then so is k^2.  False: k = 147 (least), k = 149 (least prime).
DATA = [11,23,37,41,43,59,61,79,83,97,103,107,113,121,139,143,147,149,163,167,169,
        171,173,177,181,183,191,193,199,201,203,227,237,243,249,251,263,271,283,287,
        289,293,303,313,317,321,323,347,351,353,355,359,363,367,373,379]

def oddpart(x):
    while x % 2 == 0: x //= 2
    return x

# Method 1: count the orbits of x -> 2x on Z/mZ directly.
def cosets_orbits(m):
    seen, c = bytearray(m), 0
    for x in range(1, m):
        if not seen[x]:
            c += 1
            while not seen[x]: seen[x] = 1; x = 2 * x % m
    return c

# Method 2: sum over divisors d > 1 of m of phi(d) / ord_d(2).
def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def phi(n):
    r = n
    for p in factor(n): r = r // p * (p - 1)
    return r
def order2(d):
    t = phi(d)
    for p in factor(t):
        while t % p == 0 and pow(2, t // p, d) == 1: t //= p
    return t
def cosets_formula(m):
    divs = [d for d in range(2, m + 1) if m % d == 0]
    return sum(phi(d) // order2(d) for d in divs)

def member(k, c):
    return c(k) < c(oddpart(3 * k + 1))

assert [k for k in range(3, 380, 2) if member(k, cosets_orbits)] == DATA
for c in (cosets_orbits, cosets_formula):
    # every member k < 147 has k^2 in the sequence
    assert all(member(k * k, c) for k in range(3, 147, 2) if member(k, c))
    assert (c(147), c(221), c(21609), c(16207)) == (9, 11, 42, 8)
    assert (c(149), c(7), c(22201), c(16651)) == (1, 2, 2, 1)
    assert member(147, c) and not member(147**2, c)
    assert member(149, c) and not member(149**2, c)
assert oddpart(3 * 147**2 + 1) == 16207 and oddpart(3 * 149**2 + 1) == 16651
assert factor(16651) == {16651: 1} and factor(16207) == {19: 1, 853: 1}
print("147 and 149 are terms; 21609 = 147^2 and 22201 = 149^2 are not")
print("VERIFIED")
