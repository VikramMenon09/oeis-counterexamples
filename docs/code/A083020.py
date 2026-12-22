# Conjecture (OEIS A083020): 3^(3^n) + 2 is squarefree for every n >= 0.
# Claim: 31^2 divides 3^(3^n) + 2 exactly when n >= 1 and n = 18 (mod 60).
from sympy import isprime, n_order

ROWS = [[5], [29], [5, 31, 127], [11, 693236134999],
        [5, 15679, 2372959, 5945531, 3312453269, 121032673159],
        [int("8718964248596095820291107058586077169696407240473175"
         "0085525219437990967093723439943475549906831683116791055225665629")]]

# the listed rows: complete factorizations into primes for n <= 5; row 6 starts with 5, 31
for n, row in enumerate(ROWS):
    prod = 1
    for p in row:
        assert isprime(p); prod *= p
    assert prod == 3 ** (3 ** n) + 2
assert all((pow(3, 3 ** 6, p) + 2) % p == 0 for p in (5, 31))

M = 31 ** 2
def by_euler(n):            # 3^(3^n) mod 961 with the exponent reduced mod phi(961) = 930
    return pow(3, pow(3, n, 930), M)
def by_cubing(n):           # 3^(3^n) = (...((3)^3)^3...)^3, n cubings mod 961
    x = 3
    for _ in range(n):
        x = pow(x, 3, M)
    return x

assert n_order(3, M) == 930 and pow(3, 18, 930) == 159 and pow(3, 159, M) == M - 2
for n in range(0, 400):
    r = by_euler(n)
    assert r == by_cubing(n)
    assert ((r + 2) % M == 0) == (n >= 1 and n % 60 == 18)
print("3^(3^18) + 2 = 0 mod 31^2, exponent 3^18 =", 3 ** 18)
print("VERIFIED")
