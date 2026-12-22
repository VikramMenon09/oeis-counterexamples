# Counterexample to the conjecture of Kagey in OEIS A355255: a(m,1) is a power of 2 whenever m is not.
# a(m,k) = number of distinct necklaces met from the m-bead word k under first differences mod 2.
DATA = [1, 1, 2, 1, 3, 3, 2, 1, 2, 2, 1, 2, 1, 1, 2, 1, 5, 5, 4, 5, 3, 4, 5, 5, 4, 3, 5, 4, 5, 5, 2, 1, 4,
        4, 3, 4, 3, 3, 4, 4, 3, 3, 4, 3, 4, 4, 3, 4, 3, 3, 4, 3, 4, 4, 3, 3, 4, 4, 3, 4, 3, 3, 2, 1, 4, 4,
        3, 4, 2, 3, 3, 4, 2, 2, 4, 3, 4, 3, 2, 4, 2, 2, 4, 2, 3, 4, 3, 3, 4, 4, 1, 3, 3, 2, 4, 4, 3, 2, 3,
        2, 4, 4, 2, 2, 4, 3, 3, 4, 1, 3, 4, 3, 3, 4, 2, 4, 3, 1, 4, 3, 2, 3, 4, 2, 4, 4, 2]
def rot(x, m, s=1): s %= m; return ((x << s) | (x >> (m - s))) & ((1 << m) - 1)
def step(x, m): return x ^ rot(x, m)
def canon(x, m): return min(rot(x, m, s) for s in range(m))
def count(m, k):
    seen, x = set(), k
    while True:
        c = canon(x, m)
        if c in seen: return len(seen)
        seen.add(c); x = step(x, m)
T = [1]
for m in range(1, 7): T += [count(m, k) for k in range(2**m)]
assert T[:len(DATA)] == DATA[:len(T)] and len(T) >= len(DATA)

# Method 1: direct enumeration of necklaces
row = {m: count(m, 1) for m in range(3, 24)}
assert all(v & (v - 1) == 0 for m, v in row.items() if m & (m - 1))
assert count(37, 1) == 87382
print("a(37,1) =", 87382, "= 2 * 43691")

# Method 2: algebra in F_2[x]/(x^37 - 1).  mul = product of circulants
def mul(a, b, m=37):
    r = 0
    for i in range(m):
        if b >> i & 1: r ^= rot(a, m, i)
    return r
def power(e):
    r, b = 1, 3                       # 3 = 1 + x
    while e:
        if e & 1: r = mul(r, b)
        b = mul(b, b); e >>= 1
    return r
rots = {rot(3, 37, s): s for s in range(37)}
t = 87381
assert 3 * t == 2**18 - 1 and t == 3**2 * 7 * 19 * 73
assert power(1 + t) == rot(3, 37, 12)
assert all(power(1 + t // p) not in rots for p in (3, 7, 19, 73))

# m = 37 is the first exception: smallest T >= 1 with (1+x)^(v+T) a rotation of (1+x)^v, v = 2-part of m
for m in range(24, 37):
    if m & (m - 1):
        x, v = 1, m & -m
        for _ in range(v): x = step(x, m)
        R, T = {rot(x, m, s) for s in range(m)}, 0
        while True:
            x = step(x, m); T += 1
            if x in R: break
        assert (v + T) & (v + T - 1) == 0, m
print("VERIFIED")
