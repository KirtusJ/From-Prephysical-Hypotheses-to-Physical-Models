"""Independent adverse controls and an off-grid double precision calculation."""
from pathlib import Path
import sys, csv
import numpy as np
from itertools import product, permutations
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
def need(b,m):
    if not b:raise ArithmeticError(m)
def channels():
    rng=np.random.default_rng(4496)
    # General isometries with changing success ranks. Both success and failure extremizers.
    for trial in range(30):
        n=4; m=9
        Q=np.linalg.qr(rng.normal(size=(m,n))+1j*rng.normal(size=(m,n)))[0]
        k=1+trial%3;j=1+trial%8
        matrices=(Q[j:,:k],Q[:j,k:])
        ext=[];radius=[]
        for i,B in enumerate(matrices):
            _,s,z=np.linalg.svd(B)
            v=np.zeros(n,complex)
            v[slice(k,None) if i else slice(None,k)]=z[0].conj()
            ext.append(v)
            radius.append(s[0])
        b=np.argmax(radius)
        defect=Q.copy()
        defect[j:]=0;defect[:,:k]-=Q[:,:k]
        need(abs(np.linalg.norm(defect,2)-radius[b])<1e-12,'projection intertwining')
        x=rng.normal(size=(n,60))+1j*rng.normal(size=(n,60))
        x/=np.linalg.norm(x,axis=0)
        x=np.column_stack((x,*ext))
        def angle(x,k):return np.arctan2(np.linalg.norm(x[k:],axis=0),np.linalg.norm(x[:k],axis=0))
        err=abs(angle(Q@x,j)-angle(x,k))
        d=np.arcsin(min(1,radius[b]))
        need(err.max()<d+1e-7 and abs(err[60+b]-d)<1e-7,'joint calibration')
    # Distinct environment flags for each input-output pair, so no pathway interference.
    for p,q in product([0,.01,.5,1],repeat=2):
        U=np.zeros((8,2))
        U[0,0]=np.sqrt(1-p);U[5,0]=np.sqrt(p);U[2,1]=np.sqrt(q);U[7,1]=np.sqrt(1-q)
        need(np.linalg.norm(U.T@U-np.eye(2))<1e-14 and abs(max(np.linalg.norm(U[4:,0]),np.linalg.norm(U[:4,1]))**2-max(p,q))<1e-14,'flags')
    print('PASS 30 isometries and 16 flagged channels')
def joint():
    # Independent real 3-by-3 matrices. Coordinate 2 is the blank.
    I=np.eye(3); tries=0; zero=0; cap=0
    for (a,b),n,slack in product(product((0,.2,.5,.83,1),repeat=2),(1,4,9),((0,0),(.13,0),(0,.16),(.85,.85))):
        B=np.array([a,b])
        angles=np.arccos(np.sqrt(B))
        ds=np.minimum(np.pi/2,angles/n+slack)
        A=np.sqrt(a*b);R=np.sqrt((1-a)*(1-b))
        L=int(np.argmax(ds));O=1-L
        for visibility in np.linspace(max(0,A-R),A+R,5):
            c=0 if R==0 else np.clip((visibility-A)/R,-1,1)
            dirs=I[:2].copy()
            dirs[O]=c*I[L]+np.sqrt(1-c*c)*I[O]
            ends=[]
            for s in (0,1):
                C=I.copy();C[[s,2]]=C[[2,s]]
                u=I[s];v=C@dirs[s];x=u
                h=[min(np.pi/2,j*ds[s],angles[s]+(n-j)*ds[s]) for j in range(n+1)]
                cap+=int(max(h)==np.pi/2)
                for j,t in enumerate(np.diff(h),1):
                    U=I+(np.cos(t)-1)*(np.outer(u,u)+np.outer(v,v))+np.sin(t)*(np.outer(v,u)-np.outer(u,v))
                    need(np.max(abs(U.T@U-I))<2e-14,'unitary')
                    need((abs(U.diagonal()[:2])>=np.cos(ds)-2e-14).all(),'both labels')
                    x=U@x
                    need(abs(x[s]**2-np.cos(h[j])**2)<2e-13,'stopped read')
                ends.append(C@x)
                need(abs(ends[-1][2]**2-B[s])<2e-13,'blank')
            need(abs(abs(ends[0]@ends[1])-visibility)<2e-13,'visibility')
            tries+=1;zero+=int(R==0)
    print('PASS joint',tries,'paths in pairs including',zero,'zero-radius and',cap,'branches reaching cap')
def flips():
    # Each of 80 zero-weight cells, all group elements, explicitly biased outputs.
    cases=0
    group=list(product(permutations(range(4)),product((1,-1),repeat=4)))
    for v in product((1,0,-1),repeat=4):
        if sum(map(abs,v)) not in (2,3) or next(x for x in v if x)<0:continue
        for i,b in product(range(4),(1,-1)):
            if v[i]:continue
            for p,g in group:
                def key(h):
                    w=[0]*4
                    for j in range(4):w[p[j]]=h[j]*v[j]
                    s=next(x for x in w if x)
                    return (p[i],h[i]*b,tuple(s*x for x in w)),s
                k,s=key(g)
                h,t=key([-x if v[j] else x for j,x in enumerate(g)])
                need(k==h and t==-s,'support flip')
                # A constant +1 decoder gives the same signed answer under a row-only flip.
                k1,s1=key([-x if j==i else x for j,x in enumerate(g)])
                need(s1==s and k1!=k,'adverse control')
                cases+=1
    need(cases==80*384,'count')
    print('PASS',cases,'cancellations and row-only counterchecks')
def offgrid():
    # Separate matrix solver. No imports of interval, decoder or scheduling functions.
    H=np.diag([0.,3.,1.,2.]);H[1,2]=H[2,1]=1.
    Q=np.eye(4)[[1,0,3,2]]
    def U(A):
        w,v=np.linalg.eigh(A)
        return (v*np.exp(-1j*w))@v.T.conj()
    with (here/'cross_schedule.csv').open() as f:
        rows=[list(map(int,x[2:])) for x in list(csv.reader(f))[1:]]
    def word(times,amp):
        u=np.eye(4);prev=0
        for p,center in zip((1,1,-1,1,-1,1),times,strict=True):
            u=U(.02*H+amp*p*np.pi/2*Q)@U((center-10-prev)*.001*H)@u
            prev=center+10
        return U((8000-prev)*.001*H)@u
    for a in (.99,.990257,.993875,.997225,1.,1.000041,1.003735,1.00991):
        K=0
        for sign in (-1,1):
            words=[word(r[4:],sign*a) for r in rows]
            for i,x in enumerate(rows[:8]):
                for j,y in enumerate(rows[8:],8):
                    f=np.dot(x[:4],y[:4])*(6 if np.count_nonzero(y[:4])==2 else 1)
                    u=words[j]@words[i]
                    K+=f*u.conj().T@Q@u/768
        extrema=[]
        for s in (-1,1):
            J=np.array([[1,s,0,0],[0,0,1,s]]).T/np.sqrt(2)
            extrema.extend(np.linalg.eigvalsh(s*J.T@K@J))
        bound=next(v for t,v in [(0.0001,.6732),(.003,.67235),(.007,.67027),(.01001,.66798)] if abs(a-1)<=t)
        need(min(extrema)>bound,'score')
        if a==.99:need(.668032<min(extrema)<.668033 and max(extrema)>.670,'threshold')
        print('common factor %.6f   %.9f   %.9f'%(a,min(extrema),max(extrema)))
import downstream_check as d
def secondary():
    rows=[]
    for w in [0,1]:
        pair=[]
        for h in [0,1]:
            marks=[(13,1,1),(118,1,1),(21,0,15),(182,15,0),(-324+6*h,3,6),(-108+6*h,3,6),[d.M[w],[(-1,78,23),(1,3,61)][w]][h]]+([(-32,1,1)] if w else [])
            a=d.movie(d.pair(*marks))
            b=d.movie(d.pair(*marks,(2,1,0)))
            pair.append(a)
            answer=[d.at(a[0],2),d.at(a[30],9),d.at(a[240],9),d.at(a[30]^b[30],9),d.at(a[240]^b[240],9)]
            rows.append(answer)
            for n in [168,426]:
                for x,y in zip(a[n:n+2],d.pair(d.M[w],(20,15,0))):
                    d.need(((x^y)>>(d.C-11))&((1<<41)-1)==0,'return')
            left=[(-284,1,1),(-182,1,1)]+([(-326,1,1)] if w else [])+([(-293,1,1)] if h else [])
            fixed=[d.M[w],(20,15,0),(177,0,15)]
            right=[(246-6*w,3,6),(462-6*w,3,6)]
            d.need(tuple(a[600:602])==d.pair(*left,*fixed,*right),'pair after 600')
            for g,k in [(left,-6),(fixed,0),(right,12)]:
                d.need(tuple(d.movie(d.pair(*g))[12:14])==d.pair(*[(j+k,u,v) for j,u,v in g]),'shift')
        rightmost=[(x^y).bit_length()-1-d.C for x,y in zip(*pair)]
        d.need((max(rightmost[:30]),max(rightmost[30:602]))==((4,2)[w],-14),"visible boundary")
    d.need(rows==[[0,0,0,0,0],[0,0,0,1,1],[1,1,1,1,1],[0,1,1,1,0]],"reports")
    print("PASS second family",rows)

if __name__=='__main__':
    joint();channels();secondary();flips();offgrid()
