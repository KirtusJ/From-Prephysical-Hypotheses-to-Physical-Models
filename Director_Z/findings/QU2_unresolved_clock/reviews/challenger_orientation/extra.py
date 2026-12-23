"""Follow-up. Imports functions by exec of chal.py up to its first test. Seed 7. Usage: python3 extra.py OUTFILE
X1 linearity in 8(b) not needed: n=(2,1,1), all phases pi/2, U_0=-1, Wbar a random isometry onto K=1 (neither linear nor antilinear; mixing checked > .1):
   bad(5e-4) <= bad(2e-3)/4 and < 1e-2.
X2 partial matching: n=(2,1), phases (.8,1.1),(1.), E_0 a single plane matched to 1.8 only, Wbar isometry on that plane: bad(5e-4) < 1e-2. (Expected to FAIL.)"""
import sys
src=open(__file__.replace('extra','chal')).read()
a=src.index('# C1\n'); b=src.index('# C2/C3'); c0=src.index('# Prop 8'); d=src.index('def run8')
exec(src[:a]+src[c0:d]); rng=np.random.default_rng(7); p=np.pi/2; r=[]
def fr(n): 
    K=(np.eye(4*n)-np.kron(J(n),J(1)))/2; w,S=np.linalg.eigh(K); return S[:,w>.5],S[:,w<.5]
for _ in range(8):
    Ws=[];mix=[];t0=[]
    for n1,nj in ((2,1),(2,1)):
        B,Bm=fr(2); Q=np.linalg.qr(rng.normal(size=(4,4)))[0]; J1=np.kron(J(2),np.eye(2)); L=B@Q
        mix.append(min(nrm(J1@L-L@(s*J(2))) for s in (1,-1))); Ws.append(L+.5*Bm@rng.normal(size=(4,4))); t0.append([np.pi]*2)
    r.append((round(min(mix),2),)+tuple(badw([2,1,1],[[p,p],[p],[p]],Ws,[1,1],t0,g) for g in (2e-3,5e-4)))
q=[x for x in r if x[0]>.1]
ver('X1',all(x[2]<=x[1]/4 and x[2]<1e-2 for x in q),f'qualifying {len(q)}/8: '+str([(x[0],f'{x[1]:.1e}',f'{x[2]:.1e}') for x in q]))
B,_=fr(1); r=[]
for _ in range(6):
    W=np.zeros((8,2)); W[:4]=B; W0=rng.normal(size=(8,2)); Wb,_,_=setup(2,1,[.8,1.1],[1.],[1.8],W0); W=W+.3*(W0-Wb)
    Wx,_,_=setup(2,1,[.8,1.1],[1.],[1.8],B@np.eye(2) if 0 else W); k=np.sqrt(np.sum(Wx**2)/2); r.append((round(k,3),round(badw([2,1],[[.8,1.1],[1.]],[W],[k],[[1.8]],5e-4),4)))
ver('X2',all(x[1]<1e-2 for x in r),r)
