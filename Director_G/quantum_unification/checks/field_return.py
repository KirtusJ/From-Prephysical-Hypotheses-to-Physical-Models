"""Reconstruct a returned-field composite gate and certify a continuous interval.
Replaying reads only integer phases and exact parameters, never spectral factors.
"""
import json
from pathlib import Path
from argparse import ArgumentParser
from flint import arb, acb, acb_poly, fmpq, fmpq_poly, ctx

def need(ok,label):
    if not ok: raise RuntimeError(label)

def design(m):
    z=fmpq_poly([0,1])
    d=fmpq(39,200)
    t=(1+d*d-2*z*z)/(1-d*d)
    p,q=fmpq_poly([1]),t
    for _ in range(m):
        p,q=q,2*t*q-p
    s=(p*p).integral()
    D=s(1)
    eta=fmpq(1,2**46)
    h=s*(1-eta)/D
    N=h.degree()
    need(N==4*m+1 and D>0 and h(0)==0 and h(1)==1-eta,'profile')
    J=sum((z-1)**k*z**((N-k)//2)*(h[k]*(-1)**(k//2)/2**k)
          for k in range(1,N+1,2))
    need(J.degree()==N and J(1)==0 and all(J[k]==-J[N-k] for k in range(N+1)),'odd')
    return N,D,eta,J

def propose(m,scale):
    # Heuristic only. Peel in Laurent form, truncating radii.
    ctx.prec=290
    N,D,eta,J=design(m)
    z=fmpq_poly([0,1])
    R=(z**N+J*J)/2
    roots=acb_poly(R).roots(tol=1e-40,maxprec=1100)
    inside=[r.mid() for r in roots if abs(r)<1]
    need(len(inside)==N,'factor size')
    G=acb_poly.from_roots(inside)
    g=[(G[k]/G(1)).real.mid() for k in range(N+1)]
    sq=1/arb(2).sqrt()
    p=[acb(0)]*(2*N+1)
    r=p[:]
    for k in range(N+1):
        p[2*k]=acb(0,(g[k]+g[N-k])*sq/2)
        r[2*k]=acb(arb(J[k])*sq,(g[k]-g[N-k])*sq/2)
    p[N]=acb(sq)
    angles=[]
    for n in range(2*N,0,-1):
        a=(p[-1].arg()-r[-1].arg()).mid()/2
        angles.append(int((a*scale+arb(1)/2).floor().unique_fmpz()))
        z=acb(0,a).exp()
        x=[v*z.conjugate()/2 for v in p]
        y=[v*z/2 for v in r]
        p=[(x[j]+x[j+1]-y[j]+y[j+1]).mid() for j in range(n)]
        r=[(-x[j]+x[j+1]+y[j]+y[j+1]).mid() for j in range(n)]
    angles.append(int((p[0].arg()*scale+arb(1)/2).floor().unique_fmpz()))
    return list(reversed(angles))

def certified(angles,m,scale,debug=False):
    # Rebuild the first row at Laurent powers -n,-n+2,...,n
    # of exp(i*theta), without any inverse construction.
    ctx.prec=640
    N,D,eta,J=design(m)
    need(len(angles)==2*N+1 and all(type(x) is int and abs(x)<4*scale for x in angles),'angles')
    p=[acb(0,arb(angles[0])/scale).exp()]
    r=[acb(0)]
    for t in angles[1:]:
        ph=acb(0,arb(t)/scale).exp()/2
        add=[x+y for x,y in zip(p,r)]
        sub=[x-y for x,y in zip(p,r)]
        p=[(x+y)*ph for x,y in zip([acb(0)]+add,sub+[acb(0)])]
        r=[(x-y)*ph.conjugate() for x,y in zip([acb(0)]+add,sub+[acb(0)])]
    L=len(angles)
    sq=1/arb(2).sqrt()
    # Re p = 1/sqrt(2). i Im r = i H(sin(2 theta))/sqrt(2).
    d1=sum(abs((p[k]+p[-k-1].conjugate())/2-(sq if k==N else 0)) for k in range(L))
    d2=sum(abs((r[k]-r[-k-1].conjugate())/2-(sq*arb(J[k//2]) if k%2==0 else 0)) for k in range(L))
    err2=arb(eta+1/D)+(d1+d2)*2*sq
    if debug:print('D, total mismatch, square norm bound',arb(D).str(12),(d1+d2).str(15),err2.str(15))
    return d1+d2,err2

M=40
FINE=10**18
TICK=10**10
# Matrix order. At each row, rotate on X1 and append the indicated
# combined signal, whose six contacts are specified in the paper.
def compile_rows(angles):
    N=len(angles)-1
    marks=[0]+[j for j in range(1,N) if angles[j]]+[N]
    rows=[]
    for j,k in zip(marks,marks[1:]+[N]):
        q=(angles[j]+50_000_000)//100_000_000
        need(abs(angles[j]-q*10**8)<=50_000_000,'quantization')
        scale=k-j
        phi=(3*arb.pi()*scale/256).asin()
        tick=(phi*TICK+arb(1)/2).floor().unique_fmpz()
        need(tick is not None and abs(phi-arb(tick)/TICK)<=arb(1)/2/TICK,'angle')
        rows.append([q,scale,int(tick)])
    need([sum(r[1]==k for r in rows) for k in [0,1,2]]==[1,2,160] and len(rows)==163,'merges')
    return rows
def point(rows,v,mutant=False):
    # Direct product on Z2=+1. Return distance squared from exp(i*pi*P/4).
    p,r=acb(1),acb(0)
    for j,(a,k,q) in enumerate(rows):
        if mutant and j==len(rows)//2:a=-a
        z=acb(0,arb(a)/TICK).exp()
        p,r=p*z,r*z.conjugate()
        angle=(arb(q)/TICK).sin()*(8*v)
        s,c=angle.sin_cos()
        p,r=p*c+acb(0,s)*r,r*c+acb(0,s)*p
    return 2-arb(2).sqrt()*(p.real+r.imag)
def record(angles):
    d,err2=certified(angles,M,FINE)
    need(d<arb('3e-18') and err2<arb('1.756e-12'),'uniform')
    need((arb.pi()/16).sin()>arb(39)/200,'band')
    rows=compile_rows(angles)
    # Error due to rounded X rotations + |8 v| times combined signal error
    e=err2.sqrt()+arb(163+40*162)/2/TICK
    need(e<arb('1.66e-6'),'coarse')
    eact=e+972*arb(10100).sqrt()/TICK
    need(eact<arb('1.15e-5'),'reset')
    for v in [arb(1)/3,arb(1),arb(5)]:
        need(point(rows,v)<e**2,'direct')
    bad=point(rows,arb(1),True)
    need(bad>arb('1.99'),'control')
    return dict(precision_bits=ctx.prec,m=M,d='39/200',strength=['1/3','5'],
                coefficient_error_max='3e-18',fine_operator_error_squared_max='1.756e-12',
                combined_signals=162,contacts=972,unit_radians='1e-10',
                ideal_operator_error_max='1.66e-6',
                extra_phase_error_each_contact='1e-10',vacuum_vector_error_max='1.15e-5',
                reversed_central_rotation_squared_error_min_at_1='1.99',
                columns=['initial_X1_ticks','combined_signals_in_group','rectangle_phase_ticks'],
                order='matrix product left to right, execute from right',
                rows=rows)
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    ap.add_argument('--reconstruct',action='store_true')
    a=ap.parse_args()
    angles=json.loads(Path(__file__).with_name('return_angles.json').read_bytes())
    if a.reconstruct:need(angles==propose(M,FINE),'independent synthesis check')
    data=record(angles)
    if a.save:a.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS Q11B: 322 signals merged into 162, 972 contacts over [1/3,5], reversed rotation rejected')
if __name__=='__main__':main()
