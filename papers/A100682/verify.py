# Conjecture (OEIS A100682): with b(n) = floor(C(n,4)^(1/4)),
#   b(n) = floor((n - 3/2)/24^(1/4)) for all n >= 0 except 0, 1, 6, 17, 2403, 5318.
from math import comb, isqrt

def b(n):                      # exact floor of the 4th root of C(n,4)
    return isqrt(isqrt(comb(n, 4)))

def f(n):                      # exact floor((n - 3/2)/24^(1/4))
    P = 2*n - 3                # largest k with 24*(2k)^4 <= P^4
    if P < 0:
        return -1
    return isqrt(isqrt(P**4 // 384))

DATA = [0,1,1,1,2,2,3,3,4,4,5,5,6,6,6,7,7,8,8,9,9,10,10,11,11,11,12,12,13,13,
        14,14,15,15,16,16,16,17,17,18,18,19,19,20,20,21,21,21,22,22,23,23,24]
assert [b(n + 3) for n in range(len(DATA))] == DATA      # OEIS index = n - 3

# the six listed exceptions, and no others up to 200000
assert [n for n in range(200001) if b(n) != f(n)] == [0, 1, 6, 17, 2403, 5318]

# method 1: direct evaluation
n, k = 634027531, 286454273
assert f(n) == k and b(n) == k - 1

# method 2: the integer criterion 0 <= P^4 - 24 Q^4 < 10 P^2 - 9, P = 2n-3, Q = 2k
P, Q = 2*n - 3, 2*k
D = P**4 - 24*Q**4
assert 0 < D < 10*P*P - 9
print("P =", P, " Q =", Q, " D =", D, " 10P^2-9 =", 10*P*P - 9)
assert comb(n, 4) < k**4 and k**4 - comb(n, 4) == (10*P*P - 9 - D)//384
print("k^4 - C(n,4) =", k**4 - comb(n, 4))

# further exceptions
for n, k in [(1705327318, 770468590), (55292025086, 24980992325),
             (526662551856, 237946668541), (2224492839112, 1005028093218)]:
    assert f(n) == k and b(n) == k - 1
print("VERIFIED")
