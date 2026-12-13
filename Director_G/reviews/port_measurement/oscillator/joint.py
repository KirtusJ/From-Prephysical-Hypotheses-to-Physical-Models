"""Exact MUB controls and local checks of the joint-only rank separator."""
import json,hashlib,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from latch_check import build
from dwell import base,pairs,check
from flint import arb,ctx

def guest():
    z=json.loads(Path('joint_guest.json').read_bytes())
    check(hashlib.sha256(Path('joint_guest.c').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==z['source'],'payload')
    H=np.array([[1,1],[1,-1]])
    U=np.kron(H,H)@np.diag([1,1,1j,-1j])/2
    I=np.eye(4)
    check(np.array_equal(U.conj().T@U,I) and np.array_equal(np.linalg.matrix_power(U,5),1j*I),'unitary period')
    v=np.array([1,0,0,0],complex)
    for j in range(1,5):
        w=np.linalg.matrix_power(U,j)
        check(np.array_equal(abs(w)**2,I*0+.25),'unbiased')
    rows=[]
    for i in range(625):
        x=i;rho=np.outer(v,v.conj());n=0
        for t in range(4):
            rho=U@rho@U.conj().T
            x,j=divmod(x,5)
            if j:
                P=np.diag(I[j-1])
                rho=P@rho@P
                n+=1
        check(np.trace(rho)==.25**n,'full records')
        rows.append([0,i,n,int(256*np.trace(rho).real)])
    for j in [0,1]:
        y=np.linalg.matrix_power(U,3)@v
        y[np.arange(4)%2!=j]=0
        a=U@y
        rows.append([1,j,int(256*np.vdot(a[:2],a[:2]).real),int(256*np.vdot(a[2:],a[2:]).real)])
    check(rows==z['samples'],'625 paths + two binary branches')
    return dict(all_histories=625,binary_joint_counts=rows[-2:],den=256)

def backward():
    # State matrices are row-flattened. The 4 blocks are 00,10,01,11.
    G=base().toarray()/1074
    ix=np.array([0 if type(a)==int else int(a[0]==3)+2*int(a[1]==3) for a,b in pairs])
    select=np.array([ix==k for k in range(4)],float)
    obs=select*np.array([a==b for a,b in pairs])
    s=1-2*((ix==1)|(ix==2)).astype(int)
    R=(-G)*s[:,None]*s[None,:]
    h=125/1024
    U=expm(G*h);V=expm(-G*h);W=expm(R*h)
    check(abs(U@V-np.eye(len(G))).max()<1e-12 and abs(s[:,None]*V*s[None,:]-W).max()<1e-12,'parity')
    # Compare a separate complex 26 x 26 generator on early and late samples.
    L,_=build(1,0,1/537)
    f=np.zeros(26,int);f[:16]=(np.arange(16)//4==3).astype(int)+2*(np.arange(16)%4==3)
    ii,jj=np.where(f[:,None]==f[None,:]);k=26*ii+jj
    H=L[k,:][:,k].toarray()
    P=expm(H*h)
    mask=np.array([f[ii]==i for i in range(4)])
    out=mask*(ii==jj)
    alt=(k==405).astype(complex)
    prev=0
    state=np.zeros(len(G));state[-1]=1
    history=[];mindiff=1.;peak=0.;sym=0.;err=0.;tiny=1.
    for n in range(1,8193):
        state=U@state
        if n<2:continue
        sector=select*state
        mass=obs@state
        check(min(mass)>0,'support')
        tiny=min(tiny,float(min(mass)))
        back=((obs@V@sector.T).T/mass[:,None])
        err=max(err,float(abs(back.sum(1)-1).max()))
        for a in range(4):
            m=-(back[a,a^1]+back[a,a^2])
            u=back[a,a^3]
            check(max(back[a,a^1],back[a,a^2])<0 and 0<=u and 2.1*u<=(m-u)*math.expm1(2.1*h),'row inequality')
            peak=max(peak,u/m)
            mindiff=min(mindiff,m/2-u)
        order=[0,2,1,3]
        sym=max(sym,abs(back-back[order,:][:,order]).max())
        if n in (2,4,8,16,32,64,128,256,512,1024,2048,4096,8192):
            alt=np.linalg.matrix_power(P,n-prev)@alt;prev=n
            other=(out@np.linalg.solve(P,(mask*alt).T)).T/(out@alt)[:,None]
            diff=float(abs(other-back).max())
            check(diff<1e-10,'complex replay')
            history.append(dict(n=n,prob=mass.tolist(),back=back.tolist(),alt_error=diff))
    check(sym<1e-10 and err<1e-10,'symmetry, mass')
    return dict(rows=8191*4,min_sector=tiny,min_slack=float(mindiff),max_ratio=float(peak),
                symmetry_error=float(sym),normalization_error=err,checkpoints=history)

def speed_grid(n):
    t=Q(27,5);z=2*t/537
    hi=1-z+z*z/2+z*t/(2*n)
    closed=1-16*t*t/n
    # Independent short-time rational Taylor sum. Channel step bound 13 t/n.
    A=base().tocoo()
    entries=list(zip(A.row.tolist(),A.col.tolist(),A.data.tolist()))
    x=[0]*A.shape[0];x[-1]=1
    v=Q(1);m=12
    for j in range(1,m+1):
        y=[0]*len(x)
        for i,k,c in entries:y[i]+=c*x[k]
        x=y
        v+=Q(x[-1],math.factorial(j))*(t/(1074*n))**j
    e=(13*t/n)**(m+1)/math.factorial(m+1)
    f=lambda y:arb(y.numerator)/y.denominator
    exact=(f(v)+arb(0,f(e)))**n
    check(exact<f(hi) and exact>(-f(z)).exp(),'all-full enclosure')
    if n==65536:check(closed-hi>Q(1278,100000),'separation')
    return dict(n=n,open_upper=str(hi),closed_lower=str(closed),open_replay=str(exact),
                tv_floor=str(max(0,closed-hi)),rms_needed=float((1-hi-Q(1,100))*n/t**2)**.5)
def sizes():
    N=8192
    rank=3*(N-1)-203
    dim=math.isqrt(rank-1)+1
    cf=1+3*N+9*math.comb(N,2)
    ctx.prec=120
    # The reset intensity is bounded by 2q. Total jumps are at most twice the resets.
    rate=arb(2000)/537
    prob=1-(-rate).exp()*sum(rate**k/math.factorial(k) for k in range(10))
    check(prob<arb('0.00507'),'Poisson bound')
    support=sum(math.comb(2*N,i) for i in range(19))
    # A fixed first time and a (possibly skipped) second time for each outcome.
    # Each decision has at most sixteen terminal transcripts.
    bad=arb(N)*(N+1)**4*2**16*(-arb(2)*2**19/10000).exp()
    check(bad<1,'empirical union')
    t=Q(27,5)
    z=Q(2,537)*t
    hi=1-z+z*z/2+z*t/(2*N)
    lower=(1-hi-Q(1,100))*N/(t*t)
    check(lower>Q(16679,10000)**2,'speed limit')
    return dict(speed_grid=[speed_grid(N),speed_grid(65536)],N=N,rank_lower=rank,dimension=dim,nonrepeat=math.isqrt(3*(N//2)-204)+1,
       caratheodory=cf,exact_bits=(cf-1).bit_length()+2,
       poisson_tail=str(prob),words_bound=str(support),all_approx_bits=(support-1).bit_length()+2,
       bad_draw_upper=str(bad),pair_approx_bits=21,full_survival_upper=str(hi),
       rms_square_lower=str(lower),rms_lower=float(lower)**.5)
if __name__=='__main__':
    x=dict(guest=guest(),budgets=sizes(),checks=backward())
    print(x['budgets'],{k:v for k,v in x['checks'].items() if k!='checkpoints'},flush=True)
    Path('joint.json').write_text(json.dumps(x,indent=2)+'\n')
