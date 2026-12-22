# OEIS A285429: positions of 1 in the fixed point w of s: 0 -> 11, 1 -> 100.
# Conjecture (Kimberling, 2017): a(n)/n -> (82 + sqrt(3))/47 = 1.78153...
# We check that the limit is (3 + sqrt(17))/4 = 1.78077..., a different number.
from fractions import Fraction as Fr

DATA = [1,4,5,6,7,8,11,14,17,20,23,24,25,26,27,30,31,32,33,34,37,38,39,40,41,44,
        45,46,47,48,51,52,53,54,55,58,61,64,67,70,71,72,73,74,77,80,83,86,89,90,
        91,92,93,96,99,102,105,108,109,110,111,112,115,118]
S = {"0": "11", "1": "100"}

# method 1: build s^k(1) letter by letter (a prefix of w, since s(1) starts with 1)
words = ["1"]
while len(words[-1]) < 3 * 10**5:
    words.append("".join(S[c] for c in words[-1]))
w = words[-1]
pos = [i + 1 for i, c in enumerate(w) if c == "1"]
assert pos[:len(DATA)] == DATA
assert all(words[k+1].startswith(words[k]) for k in range(len(words) - 1))

# method 2: letter counts from the matrix M = [[0,2],[2,1]] (column j = counts in s(j))
z, o, counts = 0, 1, []
for k in range(80):
    counts.append((z, o)); z, o = 2*o, 2*z + o
assert all(counts[k] == (words[k].count("0"), words[k].count("1")) for k in range(len(words)))

# exact comparison of the two constants: c = (3+sqrt17)/4 < K = (82+sqrt3)/47
# <=> 47 sqrt17 < 187 + 4 sqrt3 <=> 37553 < 35017 + 1496 sqrt3 <=> 2536^2 < 3*1496^2
assert 47**2 * 17 == 37553 and 187**2 + 48 == 35017 and 2536**2 < 3 * 1496**2

def below_c(q):     # exact test q < (3+sqrt17)/4 for a positive rational q
    t = 4*q - 3
    return t < 0 or t*t < 17
def below_K(q):     # exact test q < (82+sqrt3)/47
    t = 47*q - 82
    return t < 0 or t*t < 3
# r_k = |s^k(1)| / #1(s^k(1)) alternates around c, and lies below K for all k >= 14
for k in range(2, 80):
    q = Fr(sum(counts[k]), counts[k][1])
    assert below_c(q) == (k % 2 == 0)
    if k >= 14: assert below_K(q)
# for even k, s^k(1) ends in 1, so a(o_k) = |s^k(1)| exactly
assert all(words[k][-1] == "1" and pos[counts[k][1] - 1] == len(words[k])
           for k in range(2, len(words), 2))
for n in (10**3, 10**4, 10**5):
    print("a(%d)/%d = %.6f" % (n, n, pos[n-1] / n))
print("r_78 =", float(Fr(sum(counts[78]), counts[78][1])),
      " r_79 =", float(Fr(sum(counts[79]), counts[79][1])))
print("(3+sqrt17)/4 = 1.780776..., (82+sqrt3)/47 = 1.781533...")
print("VERIFIED")
