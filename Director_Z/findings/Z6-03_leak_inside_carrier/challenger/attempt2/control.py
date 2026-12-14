"""Control: D('--') from (1,+1), histories of length 3.
Predicates fixed before first run:
 C1: report N_tree = number of length-3 histories ending on tree vertices (no expected value asserted; printed).
 C2: report a_3 = sum over tree vertices y of v(y)^2 / 2^3 as an exact Fraction.
 C3 (self-consistency, can fail): total square weight over all endpoints equals 1 exactly.
Enumeration is by brute force over all 2^3 histories, gains multiplied explicitly.
"""
import itertools, sys
from fractions import Fraction
def succ(v, m):
    if v[0]=='T':
        return [(('T', v[1]+'0'), 1), (('T', v[1]+'1'), 1)]
    _, x, a = v
    right = ('L', x+1, 1); left = ('L', x-1, -1) if x>=2 else ('T','')
    gr = -1 if (m=='++' and a==1) else 1
    gl = -1 if (m=='--' and a==-1) else 1
    return [(right, gr), (left, gl)]
def run(m, a, t):
    v = {}; ntree = 0
    for bits in itertools.product([0,1], repeat=t):
        cur = ('L',1,a); g = 1
        for b in bits:
            cur, gg = succ(cur, m)[b]; g *= gg
        v[cur] = v.get(cur,0)+g
        if cur[0]=='T': ntree += 1
    tree = Fraction(sum(val*val for k,val in v.items() if k[0]=='T'), 2**t)
    tot = Fraction(sum(val*val for val in v.values()), 2**t)
    return ntree, tree, tot, v
if __name__=='__main__':
    m, a, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    n, tr, tot, v = run(m, a, t)
    print('m',m,'a',a,'t',t,'N_tree',n,'a_t',tr,'C3 total==1:',tot==1)
    print(sorted(v.items(), key=str))
