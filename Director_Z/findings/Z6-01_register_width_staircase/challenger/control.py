"""CONTROL. Predicate fixed before run: count unordered pairs {h,h'} of distinct
histories (a_1..a_4), a_s=+-1, x_0=0, x_s=x_{s-1}+a_s, with equal (x_4,a_4)."""
import itertools, sys
t = int(sys.argv[1])
H = list(itertools.product((1, -1), repeat=t))
def endv(a): return (sum(a), a[-1])
n = sum(1 for i in range(len(H)) for j in range(i + 1, len(H)) if endv(H[i]) == endv(H[j]))
print(f"t={t} histories={len(H)} unordered pairs of distinct histories with common end vertex = {n}")
