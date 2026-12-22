# Conjecture (OEIS A289129, Kimberling 2017): the n-th position a(n) of 0 in the
# fixed word of 00->0010, 01->011, 10->010 satisfies a(n)/n -> 5/2.
# In fact a(n)/n -> 5/2 and a(n)/n -> 7/3 along two subsequences: no limit exists.
from fractions import Fraction as F
DATA = [1, 2, 4, 5, 7, 8, 11, 12, 14, 16, 18, 19, 22, 25, 28, 29, 31, 33, 35, 37, 39,
        41, 43, 44, 47, 50, 53, 56, 59, 62, 65, 66, 68, 70, 72, 74, 76, 78, 80, 82,
        84, 86, 88, 90, 92, 94, 96, 97, 100, 103, 106, 109, 112, 115, 118, 121, 124,
        127, 130, 133, 136, 139]
RULE = {"00": "0010", "01": "011", "10": "010"}

def step(w):                 # Mathematica StringReplace: left to right, no overlap
    out, i = [], 0
    while i < len(w):
        t = RULE.get(w[i:i + 2])
        if t: out.append(t); i += 2
        else: out.append(w[i]); i += 1
    return "".join(out)

# Method 1: iterate the mapping
w = ["00"]
for n in range(27):
    w.append(step(w[-1]))
    assert w[-1].startswith(w[-2])
zeros = [i + 1 for i, c in enumerate(w[-1]) if c == "0"]
assert zeros[:len(DATA)] == DATA and zeros[9999] == 24058

# Method 2: blocks.  w_3 = 00100100110, then append (01)^k 0 and (011)^k 0, k = 2^m-1
v, lens, nz = "00100100110", {3: 11}, {3: 7}
for m in range(2, 14):
    k = 2**m - 1
    for n, b in ((2*m, "01"), (2*m + 1, "011")):
        v += b * k + "0"
        assert v == w[n]
        lens[n], nz[n] = len(v), v.count("0")

# closed forms of the theorem, and a(#zeros) = length because every word ends in 0
for m in range(2, 14):
    assert (lens[2*m], nz[2*m]) == (7*2**m - 3*m - 4, 3*2**m - 1)
    assert (lens[2*m+1], nz[2*m+1]) == (10*2**m - 3*m - 6, 4*2**m - 1)
    for n in (2*m, 2*m + 1):
        assert zeros[nz[n] - 1] == lens[n]
for m in (5, 9, 13):
    x, y = nz[2*m], nz[2*m+1]
    print("n = %d: a(n)/n = %.6f    n = %d: a(n)/n = %.6f"
          % (x, zeros[x-1] / x, y, zeros[y-1] / y))
m = 200
print("limits:", float(F(7*2**m - 3*m - 4, 3*2**m - 1)), float(F(10*2**m - 3*m - 6, 4*2**m - 1)))
print("VERIFIED")
