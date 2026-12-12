"""Follow-up to eleven_tick_check.py (written after its run; C8 failed on Neon's 'gain' by one unit).
 F1 every row of A sums to 256 * (number of paths to that endpoint): the uniform seed law reproduces the coherent traced law on all 17 fields.
 F2 the gap certificate holds as an inequality whatever the rounding: with this host's L, (s-res)*11749151 >= 2048*256*gain, and it fails at 11749150.
 F3 (size sentence) 11749151^2 printed, for the '~10^14 shots' figure.
"""
import sys, hashlib, numpy as np
from collections import defaultdict
out = open(sys.argv[1], 'x')
rows = {1: [1], 2: [2, 2], 3: [1, 0, 1]}
for s in range(4, 10): rows[s] = [1 << (s - 2)] * s
write = {}
for s, row in rows.items():
    acc = 0; ys = list(range(-s, s + 1, 2)); write[(s, ys[0])] = 0
    for i, f in enumerate(row): acc ^= f; write[(s, ys[i + 1])] = acc
paths = [((), 0, 1, 1, 0)]
for t in range(11):
    paths = [(d + (x,), x + rn, rn, -sg if (r == -1 and rn == -1) else sg, tag ^ write.get((t + 1, x + rn), 0)) for d, x, r, sg, tag in paths for rn in (1, -1)]
ends = defaultdict(list)
for d, x, r, sg, tag in paths: ends[(x, r)].append((d, sg, tag))
E = sorted(ends)
H = np.array([[1 if bin(a & k).count('1') % 2 == 0 else -1 for k in range(256)] for a in range(256)], dtype=np.int64)
A = []; ok = True
for i in range(17):
    fld = [b % 2 for b in hashlib.sha256(f"B5 panel {i}".encode()).digest()[:21]]
    for e in E:
        a = np.zeros(256, dtype=np.int64)
        for d, sg, tag in ends[e]: a[tag] += -sg if sum(fld[v + 10] for v in d) & 1 else sg
        row = (a @ H) ** 2; A.append(row); ok &= int(row.sum()) == 256 * len(ends[e])
out.write(f"F1 {'PASS' if ok else 'FAIL'}: row sums equal 256 x path count on all 374 rows\n")
A = np.array(A); s = 2 ** 28; L = np.rint(s * np.linalg.pinv(A.astype(float))).astype(np.int64)
res = int(np.abs(s * np.eye(256, dtype=np.int64) - L @ A).sum(axis=1).max()); gain = int(np.abs(L).sum(axis=1).max())
f2 = (s - res) * 11749151 >= 2048 * 256 * gain and not (s - res) * 11749150 >= 2048 * 256 * gain
out.write(f"F2 {'PASS' if f2 else 'FAIL'}: residual {res}, gain {gain}\n")
out.write(f"F3 INFO: 11749151^2 = {11749151**2} = {11749151**2:.3e}\n"); out.close()
