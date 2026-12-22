# A111390: a(1)=1, a(n) = least unused k with |d(k)-d(a(n-1))| = 1.  A114111: its record places.
import numpy as np
NS, RT, N = 10**5, 30000, 13301   # non-squares up to NS, squares up to RT^2, terms wanted
A111390 = [1,2,4,3,9,5,25,6,16,8,49,7,121,10,81,12,64,18,625,14,169,11,289,13,361,15,529,17,
 841,19,961,21,1369,22,1681,23,1849,26,2209,27,2401,20,729,24,36,30,100,40,196,42,225,
 48,256,54,441,56,484,66,676,70,1089,78,1156,80]
# In A, a class with no member in the tables only has members above them, so it cannot win.
A114111 = [1,2,3,5,7,11,13,19,29,31,33,35,37,39,41,67,69,71,73,75,77] + list(range(9687, 9746, 2))
# Divisor counts by sieving: d(m) = #{k | m},  d(m^2) = sum over k | m of 2^omega(k)
d1 = np.zeros(NS + 1, int); d2 = np.zeros(RT + 1, int); w = np.ones(RT + 1, int)
for p in range(2, RT + 1):
    if w[p] == 1: w[p::p] *= 2    # w[k] = 2^omega(k); w[p] is still 1 only for primes p
for k in range(1, NS + 1): d1[k::k] += 1
for k in range(1, RT + 1): d2[k::k] += w[k]
issq = np.zeros(NS + 1, bool); issq[np.arange(317)**2] = True
# Method A: one increasing queue per divisor count
cls = {}
for m in range(1, NS + 1):
    if not issq[m]: cls.setdefault(int(d1[m]), []).append(m)
for m in range(1, RT + 1): cls.setdefault(int(d2[m]), []).append(m*m)
ptr = dict.fromkeys(cls, 0); ptr[1] = 1
a, d, ds = [1], 1, [1]
while len(a) < N:
    v, d = min((cls[e][ptr[e]], e) for e in (d - 1, d + 1) if e in cls and ptr[e] < len(cls[e]))
    ptr[d] += 1; a.append(v); ds.append(d)
def records(s):
    out, top = [], 0
    for i, x in enumerate(s, 1):
        if x > top: top = x; out.append(i)
    return out
R = records(a)
assert a[:64] == A111390 and R[:len(A114111)] == A114111
assert a[64:76] == [1024,60,4096,72,59049,84,531441,90,9765625,96,244140625,108]
i = R.index(9687)                 # R[i] is A114111(i+1)
assert i == 21 and R[i:i+1799] == list(range(9687, 13284, 2)) and R[i+1799] == 13299
print("A114111(1820), A114111(1821) =", R[1819], R[1820])
for n in range(13281, 13287): print(n, a[n-1], ds[n-1])
assert a[13282] == 29**6 and a[13284] == 113**4 and a[13298] == 157**4
# Method B: divisor counts from a search over prime factorisations, and the literal
# greedy rule (scan all unused candidates in increasing order), no queues
P = [p for p in range(2, NS) if d1[p] == 2]
D1, D2 = np.zeros(NS + 1, int), np.zeros(RT + 1, int)
def dfs(j, m, c1, c2):            # c1 = d(m), c2 = d(m^2); next prime index is j
    D1[m] = c1
    if m <= RT: D2[m] = c2
    while j < len(P) and m * P[j] <= NS:
        q, e = m * P[j], 1
        while q <= NS: dfs(j + 1, q, c1*(e + 1), c2*(2*e + 1)); q *= P[j]; e += 1
        j += 1
dfs(0, 1, 1, 1)
val = np.concatenate([np.flatnonzero(~issq), np.arange(1, RT + 1)**2])
dv = np.concatenate([D1[~issq], D2[1:]]); o = np.argsort(val); val, dv = val[o], dv[o]
b, e, dv[0] = [1], 1, -9          # -9 marks a used number
while len(b) < N:
    k = int(np.argmax(np.abs(dv - e) == 1)); e = int(dv[k]); b.append(int(val[k])); dv[k] = -9
assert a == b
print("VERIFIED")
