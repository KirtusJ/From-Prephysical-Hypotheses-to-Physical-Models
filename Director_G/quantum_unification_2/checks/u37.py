"""Split E8 gauge probes. The guest uses permutations and explicit roots.
This verifier expands characters by cyclic convolution and tests all adaptive cells.
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, formal, payload
from u30 import VISIBLE, HIDDEN, dot, roots
from u34 import VB, HB, C, R, T

VC = [(-1,-1,0,2), (-1,2,0,-1), (2,-1,0,-1)]
HC = [(1,1,2), (-2,-1,1), (2,-2,-2), (-1,2,-1)]
GROUPS = [(VISIBLE, HIDDEN), (VB, HB), (VC, HC)]
PERM = list(permutations(range(4)))
ROOT = roots()


def columns(g):
    v, h = GROUPS[g]
    return [tuple(x+(0,)*(8-len(x)) for x in mat) for mat in (list(zip(*v,strict=True)), h)]


def radical(a,b):
    # Sign of a + b sqrt(2) by rational comparisons.
    if a < 0:
        return -radical(-a,-b)
    if b < 0:
        return 1 if a*a>2*b*b else -1
    return int(a+b>0)


def gap(P, Q):
    best = (2000,0)
    for (a,b), (c,d) in product(P,Q):
        x,y = a-c,b-d
        z = radical(x,y)
        x,y = x*z,y*z
        if radical(x-best[0], y-best[1]) < 0:
            best = x,y
    return best


def phases(g, w, q):
    # Sum the two spectra, 248 dimensions each. Rather than constructing
    # roots, convolve the two signs per coordinate of the spinor and
    # count integer-root contributions on coordinate pairs.
    counts = [0]*q
    counts[0] = 16
    for block in columns(g):
        a = [dot(row,w) for row in zip(*block,strict=True)]
        for x,y in combinations(a,2):
            for v in (x+y,x-y,-x+y,-x-y):
                counts[v%q] += 1
        u = Counter({(0,0):1})
        for x in a:
            z = Counter()
            for (r,p), n in u.items():
                z[(r+x)%(2*q),p] += n
                z[(r-x)%(2*q),1-p] += n
            u = z
        for (r,p),n in u.items():
            if not p:
                need(r%2==0,'root integral')
                counts[r//2] += n
    need(sum(counts)==496 and all(counts[i]==counts[-i] for i in range(q)), 'phase data')
    return tuple(counts)


@cache
def normed(g, w, q):
    return phases(g, (0,)+w, q)


def signature(g, w, q, p):
    return normed(g, tuple((w[i]-w[p[0]])%q for i in p[1:]), q)


def charges(g):
    t = []
    for block in columns(g):
        for a in ROOT:
            t.append(tuple(dot(a,x)//2 for x in block))
    return t + [(0,0,0,0)]*16


def basics():
    rows = [[1,len(ROOT),len(PERM),0,0]]
    for i,j,k,l in combinations_with_replacement(range(8),4):
        s = sum(r[i]*r[j]*r[k]*r[l] for r in ROOT)
        need(s==192*((i==j)*(k==l)+(i==k)*(j==l)+(i==l)*(j==k)),'fourth tensor')
    for i,j in combinations_with_replacement(range(8),2):
        need(sum(r[i]*r[j] for r in ROOT)==240*(i==j),'second tensor')
    for n in range(3):
        g0,g1 = ([[dot(x,y) for y in mat] for x in mat] for mat in columns(n))
        need(all(g0[i][j]+g1[i][j]==16*(i==j)-4 for i,j in product(range(4),repeat=2)),
             'combined source')
        need(all(not sum(v) for a in (g0,g1) for v in a),'common sum')
        mag = [sum(x*x for row in g for x in row) for g in (g0,g1)]
        tr = [sum(g[i][i] for i in range(4)) for g in (g0,g1)]
        t = charges(n)
        sizes = [dot(z,z) for z in t]
        need(sum(sizes)==60*sum(tr) and dot(sizes,sizes)==12*(dot(tr,tr)+2*sum(mag)),
             'traces')
        rows.append([2,n,*mag,sum(sizes),dot(sizes,sizes)])
        for k in (1,2,3):
            hist = Counter(abs(w[0]+w[k]) for w in t)
            need(max(hist)<=4,'pair supports')
            ws = tuple(int(j in (0,k)) for j in range(4))
            s = phases(n, ws, 9)
            need((s[0],*(2*z for z in s[1:5]))==tuple(hist[j] for j in range(5)),'weight expansion')
            rows.append([3,n,k,*(hist[i] for i in range(5))])
    return rows


def one():
    out = []
    for q in range(2,8):
        n = c = 0
        for w in combinations_with_replacement(range(q),3):
            a,b = ({signature(k,(0,)+w,q,p) for p in PERM} for k in range(2))
            c += bool(a & b)
            n += 1
        need(n==c,'paired equal signatures')
        out.append([4,q,n,c])
    s = []
    for k in range(3):
        z = {signature(k,(0,1,3,6),8,p) for p in PERM}
        s.append({(a[0]-a[4],a[1]-a[3]) for a in z})
    for i,j in combinations(range(3),2):
        out.append([5,i,j,*gap(s[i],s[j])])
    need(out[-3:]==[[5,0,1,-32,24],[5,0,2,8,-4],[5,1,2,28,-12]],'strict gaps')
    return out


def readout(q):
    # Use all words modulo a common shift. Each pair (i,j) specifies
    # the same two physical states across all settings.
    ws = [(0,)+w for w in product(range(q),repeat=3)]
    def read(s):
        return s[0]-s[2 if q==4 else 1]

    obs = [[read(signature(k,w,q,p)) for k in range(3) for p in PERM] for w in ws]
    if q==2:
        i = PERM.index((3,2,1,0))
        need(all(row[0]==row[24+i] for row in obs),'all binary words')
    else:
        # Use complements to start every word with zero.
        ix = [ws.index(w) for w in [(0,1,1,0),(0,1,0,1),(0,0,1,1)]]
        m = [tuple(r[i] for r in (obs[j] for j in ix)) for i in range(72)]
        pattern = [(-8,19,19),(73,19,19),(19,19,19)] if q==3 else [
            (16,32,64),(64,64,128),(32,32,32)]
        for k,p in enumerate(pattern):
            need(set(m[24*k:24*k+24]) == set(permutations(p)), 'code')
    alias = sum(all(v[0]==v[j] for v in obs) for j in range(24,48))
    pairs = [(i,j) for i,j in combinations(range(72),2) if i//24!=j//24]
    sizes = [[abs(row[i]-row[j]) for i,j in pairs] for row in obs]
    best = max(min(max(x,y) for x,y in zip(a,b,strict=True))
               for a,b in combinations(sizes,2))

    def mask(it):
        return sum(1<<k for k in it)
    same = [mask(k for k,d in enumerate(u) if not d) for u in sizes]
    count, labels = 0, {}
    for w,row in zip(ws,obs,strict=True):
        cells = {v:mask(k for k,(i,j) in enumerate(pairs) if row[i]==row[j]==v) for v in set(row)}
        worst = {v:min((s & t).bit_count() for t in same) for v,s in cells.items()}
        count += not any(worst.values())
        if q==3:
            key = [(4,),(1,3),(2,2),(1,1,2)].index(tuple(sorted(Counter(w).values())))
            adversary = (496,10,19,28)[key]
            labels.setdefault(key,[]).append(worst[adversary])
    out = [[6,q,len(ws),alias,count,best]]
    if q==3:
        for k in range(4):
            need(min(labels[k])>0,'adaptive obstruction')
            out.append([7,k,len(labels[k]),(496,10,19,28)[k],min(labels[k])])
    return out


def flat():
    out = []
    for k,(g,h) in enumerate([(0,R),(0,T),(1,R)]):
        t = charges(g)
        weights = [dot(y,a)//2 for a in (C,h) for y in ROOT]+[0]*16
        z = sum(not any(w) for w in t)
        # A finite Fourier projection, without removing the zero weights first.
        mean = 0
        for p in product(range(3),repeat=3):
            for ell,w in zip(weights,t,strict=True):
                mean += (-1 if ell%2 else 1) * (2 if dot(p,w[:3])%3==0 else -1)
        need(mean%54==0,'Fourier normalization')
        miss = sum(any(w) and not any(x%3 for x in w) for w in t)
        need(not miss,'nonzero residual')
        out.append([8,k,z,mean//54,miss])
    return out



def reduce_by(num,den):
    """Monic integer long division, terms in ascending order."""
    need(den[-1]==1,'monic denominator')
    r = list(num)
    d = len(den)-1
    c = [0]*(len(r)-d)
    for k in reversed(range(len(c))):
        v = c[k] = r[k+d]
        for j,u in enumerate(den):
            r[k+j] -= v*u
    need(not any(r[d:]),'leading terms')
    return tuple(c),tuple(r[:d])


@cache
def cyclo(q):
    a = (-1,)+(0,)*(q-1)+(1,)
    for j in range(1,q):
        if not q%j:
            a,r = reduce_by(a,cyclo(j))
            need(not any(r),'cyclotomic divisor')
    return a


def support(w):
    return [set(tuple(sorted(dot(z,r) for r in u)) for z in set(permutations(w)))
            for u in [charges(g) for g in range(3)]]


def expanded(w):
    u = support(w)
    size = max(max(abs(s[0]),abs(s[-1])) for a in u for s in a)
    return size,[[tuple(h.get(j,0) for j in range(-size,size+1)) for h in map(Counter,t)] for t in u]


def disjoint(t):
    return all(a.isdisjoint(b) for a,b in combinations(t,2))


def all_orders(records):
    from math import isqrt
    choices = {9:(0,2,4,6),10:(0,1,4,7),12:(0,2,5,9)}
    m0,default = expanded((0,1,3,6))
    need(m0==23 and disjoint(list(map(set,default))), 'distinct formal characters')
    bound = 8*m0**2
    phi = list(range(bound+1))
    for p in range(2,bound+1):
        if phi[p]==p:
            for k in range(p,bound+1,p):
                phi[k]-=phi[k]//p
    qs = [q for q in range(8,bound+1) if phi[q]<=2*m0]
    need(len(qs)==83 and max(qs)==150,'finite tail')
    need(len(records)==len(qs)+1,'certificate count')
    result=[]
    for q,line in zip(qs,records[:-1],strict=True):
        fields=list(map(int,line.split()))
        need(len(fields)==6,'certificate row')
        p,r=fields[-2:]
        m,tab = expanded(choices[q]) if q in choices else (m0,default)
        # Exact reduction over Z, independent of finite-field certificates.
        f=cyclo(q)
        need(len(f)==phi[q]+1,'degree')
        need(disjoint([{reduce_by(v,f)[1] for v in lst} for lst in tab]),'exact collision')
        if q in choices:
            need(not disjoint([{reduce_by(v,f)[1] for v in lst} for lst in default]),
                 'false exception')
        # Validate the guest-provided root. A different valid prime/root
        # would still certify the same result.
        need(100000 < p < 1000000 and all(p%d for d in range(2,isqrt(p)+1)), 'prime')
        need(0<r<p and pow(r,q,p)==1 and all(pow(r,j,p)!=1 for j in range(1,q)),
             'order')
        pw = [pow(r,j,p) for j in range(2*m+1)]
        need(disjoint([{dot(v,pw)%p for v in lst} for lst in tab]),'modular collision')
        result.append([9,q,phi[q],m,p,r])
    result.append([10,m0,bound,len(qs)])
    return result


def main():
    rows = basics()+one()+readout(2)+readout(3)+readout(4)+flat()
    recorded = payload('U37_Loops')
    rows += all_orders(recorded[len(rows):])
    need(recorded==[' '.join(map(str,w)) for w in rows],'loop evidence')
    print('PASS U37.',len(rows),'guest rows and',len(formal('GaugeSource','U37')),
          'recorded Lean declarations.')


if __name__=='__main__':
    main()
