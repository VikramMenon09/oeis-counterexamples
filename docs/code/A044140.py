# A044140: numbers k such that "02" occurs in the base-7 representation of k
# but not in that of k-1.  Conjecture (Barker 2019):
# a(n) = a(n-1) + a(n-8) - a(n-9) for n > 9.

DATA = [51,100,149,198,247,296,345,357,394,443,492,541,590,639,688,700,737,786,
835,884,933,982,1031,1043,1080,1129,1178,1227,1276,1325,1374,1386,1423,1472,
1521,1570,1619,1668,1717,1729,1766,1815]
N = 7**6

# Method A: write out the digit string
def base7(k):
    s = ""
    while k: s = str(k % 7) + s; k //= 7
    return s or "0"
A = []
prev = False
for k in range(1, N):
    cur = "02" in base7(k)
    if cur and not prev: A.append(k)
    prev = cur

# Method B: arithmetic only. "02" stands at places i+1, i exactly when
# k >= 7^(i+2) and 2*7^i <= k mod 7^(i+2) < 3*7^i. Mark these intervals.
mark = bytearray(N)
q = 1
while 49 * q < N:
    for m in range(49 * q, N, 49 * q):
        mark[m + 2*q : m + 3*q] = b"\x01" * q
    q *= 7
B = [k for k in range(1, N) if mark[k] and not mark[k-1]]
assert A == B
assert A[:len(DATA)] == DATA

a = [None] + A
rec = lambda n: a[n-1] + a[n-8] - a[n-9]
assert all(a[n] == rec(n) for n in range(10, 58))
assert (a[57], a[50], a[49]) == (2452, 2158, 2109)
assert a[58] == 2499 and rec(58) == 2501
assert [base7(k) for k in (2498, 2499, 2500, 2501)] == ["10166", "10200", "10201", "10202"]
# gaps of length > 7^(j-2) after 7^j + 2*7^(j-2)
for j in (4, 5):
    s = 7**j + 2 * 7**(j-2)
    assert s in A and not any(s < x < s + 7**(j-2) for x in A)
print("a(58) =", a[58], " predicted", rec(58))
print("VERIFIED")
