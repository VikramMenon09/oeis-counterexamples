# Conjecture (OEIS A289004, Kimberling 2017): the lengths of the iterates of the
# mapping 00->0010, 01->001, 10->010 (start 00) satisfy the order-10 recurrence
# below.  It holds for n <= 21 and fails at n = 22 (268184 letters, not 268182).
from math import isqrt
DATA = [2, 4, 7, 11, 18, 31, 52, 89, 151, 257, 438, 748, 1277, 2179, 3719, 6348,
        10837, 18499, 31579, 53908, 92027, 157099, 268182, 457812, 781531, 1334153,
        2277532, 3887973, 6637157, 11330291, 19341939, 33018621, 56366084, 96222539,
        164261491, 280410777, 478689212]
COEF = [2, -1, 0, 2, -1, 0, 1, -1, 0, -1]
a = DATA[:10]
while len(a) < 60:
    a.append(sum(c * a[-1 - i] for i, c in enumerate(COEF)))
assert a[:len(DATA)] == DATA

def step(w, rule):           # Mathematica StringReplace: left to right, no overlap
    out, i = [], 0
    while i < len(w):
        t = rule.get(w[i:i + 2])
        if t: out.append(t); i += 2
        else: out.append(w[i]); i += 1
    return "".join(out)

# Method 1: build the words, for A289001 and the three sister mappings
rules = [("001", "010"), ("010", "010"), ("100", "010"), ("100", "100")]
L = None
for r01, r10 in rules:
    w, lens = "00", []
    for n in range(24):
        lens.append(len(w))
        w = step(w, {"00": "0010", "01": r01, "10": r10})
    if L is None: L = lens
    assert lens == L
assert L[:22] == a[:22]
assert (L[22], a[22], L[23], a[23]) == (268184, 268182, 457819, 457812)

# Method 2: the word is the Pell word, whose 1s sit at floor(m(2+sqrt 2)), so
# ones(N) = floor((N+1)(2-sqrt 2)/2); integers only
def ones(N):
    return (2*(N + 1) - isqrt(2*(N + 1)**2) - 1) // 2
p = "0"
while len(p) < 5000:
    p = p.replace("1", "x").replace("0", "001").replace("x", "0")
c = 0
for N in range(1, 5001):
    c += p[N - 1] == "1"
    assert ones(N) == c
M = [2]
for n in range(200):
    P = M[-1] // 2
    M.append(4*P - ones(2*P) + M[-1] % 2)
assert M[:24] == L
print("n : letters in iterate : recurrence")
for n in (20, 21, 22, 23, 30, 40, 50):
    print(n, M[n], a[n])
assert [n for n in range(60) if M[n] != a[n]] == list(range(22, 60))
print("growth", M[200] * 10**12 // M[199], " (1+1/sqrt 2 = 1.707106781186...)")
print("VERIFIED")
