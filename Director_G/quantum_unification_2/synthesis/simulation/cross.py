"""Check occupations with a complex density-matrix ODE and analytic intervals."""
import os
import sys
import math
import csv
import argparse
from pathlib import Path

# Limit independent numerical backends. No simulation here uses a GPU.
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.integrate import solve_ivp

sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]],complex)
sz=np.diag([1.,-1.]).astype(complex)
M=np.kron(sz,np.eye(2))
L=np.kron(sx,sz)
T=np.kron(sx,(3*sx+4*sy)/5)


def check(c,reason):
    if not c:
        raise ArithmeticError(reason)


def propagate(q,s,z,A,d,m,tau):
    # Different azimuth and constant offset. Integrate the 4 by 4 projector
    # directly by the commutator equation, in units of conformal time.
    shift=.217
    p=z+q*(A+shift)
    def H(f):
        return (math.sqrt(s)*T + (p-q*(A*f+shift))*L + (m+m*d*f)*M)
    def proj(side):
        energy,u=np.linalg.eigh(H(side))
        take=u[:,side*energy>0]
        check(take.shape==(4,2),"rank")
        return take@take.conj().T
    def rhs(t,v):
        r=v.reshape(4,4)
        h=H(math.tanh(t/tau))
        return (-1j*(h@r-r@h)).ravel()
    off=18*tau
    t=np.linspace(-off,off,37)
    sol=solve_ivp(rhs,(-off,off),proj(-1).ravel(),method="DOP853",
                  rtol=1.e-12,atol=2.e-14,t_eval=t)
    check(sol.success and len(sol.t)==len(t),"ODE")
    r=sol.y.T.reshape(len(t),4,4)
    error=max(np.max(np.abs(r@r-r)),np.max(np.abs(r.conj().transpose(0,2,1)-r)),
              np.max(np.abs(np.trace(r,axis1=1,axis2=2)-2)))
    obs=np.trace(proj(1)@r[-1])/2
    check(abs(obs.imag)<1.e-10 and error<1.e-9,"projection")
    return float(obs.real),float(error),int(sol.nfev)


def cases():
    for q in range(-4,5):
        for s,z in [(0.,0.),(.1,0.),(.05,-.1),(.15,.1),(.41,-.89)]:
            yield q,s,z,1.,.2,1.,.5
    # Reversed oriented pair at different d. qA=0.5 also gives u=v
    # when d=.25 and m=1.
    for z in [0.,.1]:
        yield 1,.1,z,.5,.25,1.,.5
        yield 2,.1,z,math.sqrt(15.)/8.,1./3.,.75,.5
        yield 1,.1,z,math.sqrt(15.)/8.,7./9.,9./8.,.5
    for q in [0,1,-3]:
        yield q,.12,-.04,0.,0.,1.,.4
        yield q,.12,-.04,.7,0.,1.,.4
        yield q,.12,-.04,0.,.5,1.,.4


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output",type=Path)
    args=ap.parse_args()
    dest=args.output.resolve()
    dest.mkdir(parents=True,exist_ok=True)
    data=[(*c,*propagate(*c)) for c in cases()]
    check(len(data)==len(set(row[:7] for row in data))==60,"test coverage")
    check(abs(data[46][7]-data[47][7])<1.e-10,"ambiguous slice")
    check(abs(data[49][7]-data[50][7])>1.e-4,"off-axis control")
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from laboratory import exact,build,Engine
    work=dest/"ode-build"
    work.mkdir(exist_ok=True)
    e=Engine(build(work))
    report=[]
    for q,s,z,A,d,m,tau,y,err,nf in data:
        e.setup(4096,16.,tau)
        a=exact(q,s,z,A,d,m,tau)
        b=e.mode(q,s,z,A,d,m)
        report.append((q,s,z,A,d,m,tau,y,b,a,nf,err,abs(y-a),abs(y-b)))
    with (dest/"cross.csv").open("w",encoding="utf8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow("q s z A d m tau commutator cf4 analytic evaluations defect analytic_error cf4_error".split())
        w.writerows(report)
    print(len(report),"commutator controls")
    for i,tol in [(-3,1.e-9),(-2,5.e-10),(-1,1.e-8)]:
        diff=max(r[i] for r in report)
        print(("Projector defect","Analytic error","CF4 error")[i],diff)
        check(diff<tol,"control discrepancy")


if __name__=="__main__":
    main()
