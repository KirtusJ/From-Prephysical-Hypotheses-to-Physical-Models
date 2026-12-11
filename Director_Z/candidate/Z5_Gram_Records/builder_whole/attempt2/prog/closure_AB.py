"""Follow-up to closure_iff.py run 1 (written after run 1; P3 there FAILED for B = H and is kept).
Predicate fixed before this run:
 P3' for every sampled (A, B, C_0, C_1): Y = (A (x) B) W is in the class  <=>  all B C_x are
     class steps of one common degree c'; deg Y = d_A c'.
 P5  the explicit counterexample A = I, B = H, C_0 = C_1 = H (common degree 2): Y not in class.
Exact Gaussian-integer arithmetic, M = 4, |R| = 2, N = 2; seed 20261113, 100000 pairs per (A,B).
Usage: python3 closure_AB.py <absolute result path>
"""
import sys, itertools, numpy as np
f = open(sys.argv[1], 'x')
def log(s): print(s); f.write(s+'\n'); f.flush()
def cmul(ar, ai, br, bi): return ar@br - ai@bi, ar@bi + ai@br
def is_class(re, im):
    nz = (re!=0)|(im!=0); unit = (re*re+im*im==1)
    ent = np.all(~nz|unit, axis=(-1,-2)); rows = nz.sum(-1); cols = nz.sum(-2); D = cols[...,0]
    cnt = np.all(rows==D[...,None],-1)&np.all(cols==D[...,None],-1)&(D>0)
    pr, pi = cmul(np.swapaxes(re,-1,-2), -np.swapaxes(im,-1,-2), re, im)
    n = re.shape[-1]; g = np.all(pr==D[...,None,None]*np.eye(n,dtype=np.int64),axis=(-1,-2))&np.all(pi==0,axis=(-1,-2))
    ok = ent&cnt&g; return ok, np.where(ok, D, -1)
vals = [(0,0),(1,0),(0,1),(-1,0),(0,-1)]
allm = list(itertools.product(vals, repeat=4))
Mr = np.array([[v[0] for v in m] for m in allm],np.int64).reshape(-1,2,2)
Mi = np.array([[v[1] for v in m] for m in allm],np.int64).reshape(-1,2,2)
okM, dM = is_class(Mr, Mi); cl = np.nonzero(okM)[0]
rng = np.random.default_rng(20261113); K = 100000
def draw():
    a = rng.integers(0,len(Mr),K); b = rng.choice(cl,K); return np.where(rng.random(K)<0.5,b,a)
k0, k1 = draw(), draw()
P = lambda r,i: (np.array(r,np.int64), np.array(i,np.int64))
As = [('I',P([[1,0],[0,1]],[[0,0],[0,0]])),('H',P([[1,1],[1,-1]],[[0,0],[0,0]])),('Hi',P([[1,0],[1,0]],[[0,1],[0,-1]]))]
Bs = [('H',P([[1,1],[1,-1]],[[0,0],[0,0]])),('Hi',P([[1,0],[1,0]],[[0,1],[0,-1]])),('swap*i',P([[0,0],[0,0]],[[0,1],[1,0]]))]
log("seed 20261113; command: python3 closure_AB.py "+sys.argv[1])
for bn,(Br,Bi) in Bs:
    BC0 = cmul(Br[None],Bi[None],Mr[k0],Mi[k0]); BC1 = cmul(Br[None],Bi[None],Mr[k1],Mi[k1])
    o0,d0 = is_class(*BC0); o1,d1 = is_class(*BC1); cond = o0&o1&(d0==d1)
    for an,(Ar,Ai) in As:
        okA,dA = is_class(Ar[None],Ai[None]); assert okA[0]
        Kr,Ki = np.kron(Ar,Br)-np.kron(Ai,Bi), np.kron(Ar,Bi)+np.kron(Ai,Br)
        Wr = np.zeros((K,4,4),np.int64); Wi = np.zeros_like(Wr)
        Wr[:,:2,:2]=Mr[k0]; Wi[:,:2,:2]=Mi[k0]; Wr[:,2:,2:]=Mr[k1]; Wi[:,2:,2:]=Mi[k1]
        Yr,Yi = cmul(Kr[None],Ki[None],Wr,Wi); okY,dY = is_class(Yr,Yi)
        iff = np.all(okY==cond); deg = np.all(dY[cond]==dA[0]*d0[cond])
        log(f"P3' B={bn} A={an}: pairs {K}, condition {int(cond.sum())}, Y in class {int(okY.sum())}, iff {'PASS' if iff else 'FAIL'}, degree {'PASS' if deg else 'FAIL'}")
Hr,Hi_ = P([[1,1],[1,-1]],[[0,0],[0,0]])
Yr = np.kron(np.eye(2,dtype=np.int64), Hr@Hr); ok,_ = is_class(Yr[None], np.zeros_like(Yr)[None])
log(f"P5 (I(x)H)(diag(H,H)) = I(x)2I in class: {bool(ok[0])} -> {'PASS' if not ok[0] else 'FAIL'}")
f.close()
