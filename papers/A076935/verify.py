# Counterexample to the conjecture of Cloitre in OEIS A076935:
# a(n) = floor(c n) or floor(c n)+1, c the real root of 1-2x+x^2-x^3+x^4-x^5.
DATA = [1, 1, 2, 2, 3, 4, 4, 5, 5, 6, 7, 7, 8, 9, 9, 10, 10, 11, 12, 12, 13, 13, 14, 15, 15, 16, 17, 17, 18,
        18, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 25, 25, 26, 26, 27, 28, 28, 29, 30, 30, 31, 31, 32, 33,
        33, 34, 34, 35, 35, 36, 37, 37, 38, 39, 39, 40, 40, 41, 42, 42, 43, 43, 44, 44]
N = 61371
def floor_c(n):
    # floor(c n) by bisection on integers: P is strictly decreasing, P(k/n) > 0 iff k/n < c
    lo, hi = 0, n
    while hi - lo > 1:
        k = (lo + hi) // 2
        if n**5 - 2*k*n**4 + k**2*n**3 - k**3*n**2 + k**4*n - k**5 > 0: lo = k
        else: hi = k
    return lo

# Method 1: the recurrence as written
a = [0, 1]
for n in range(2, N + 1):
    x1 = a[n-1]; x2 = a[x1]; x3 = a[x2]; x4 = a[x3]; x5 = a[x4]
    a.append(n - x1 + x2 - x3 + x4 - x5)
assert a[1:len(DATA)+1] == DATA
assert (x1, x2, x3, x4, x5) == (36669, 21910, 13091, 7822, 4673)
assert a[N] == 36670 and floor_c(N) == 36668
bad = [n for n in range(1, N + 1) if a[n] - floor_c(n) not in (0, 1)]
assert bad == [N]
print("a(61371) =", a[N], " floor(61371 c) =", floor_c(N), " first failure:", bad[0])

# Method 2: keep only the values v and the last index at which each occurs
# (the sequence is nondecreasing with steps 0 or 1), and look a(x) up by bisection
from bisect import bisect_left
last = [0, 1]          # last[v] = largest n so far with a(n) = v
def look(x): return bisect_left(last, x)
val = 1
for n in range(2, N + 1):
    s, y = n, val
    for sign in (-1, 1, -1, 1, -1):
        s += sign * y
        y = look(y)
    assert s in (val, val + 1)
    if s == val: last[val] = n
    else: last.append(n); val = s
assert val == 36670
print("VERIFIED")
