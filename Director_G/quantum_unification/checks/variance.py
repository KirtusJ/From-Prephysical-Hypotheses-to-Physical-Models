"""Exact checks for the proposed quadratic variance threshold.
Test isotropic scalar moment identities independently of availability of
a physical readout. No integration over the Haar group in this test.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import ceil,factorial
from pathlib import Path
import json

def need(ok,msg):
    if not ok:raise RuntimeError(msg)

def lead():
    # Frequencies along the first coordinate and weights reduced to denominator 64.
    kernels=[[(0,32),(5,32)],[(3,32),(4,32)],[(5,14),(3,50)]]
    out=[]
    for j in range(3):
        out.append([sum(F(w*(-f*f)**j,64*factorial(2*j)) for f,w in u) for u in kernels])
    need(out[:2]==[[F(1)]*3,[F(-25,4)]*3],'common lower jets')
    need(out[2]==[F(i,48) for i in [625,337,400]],'fourth')
    # Separated Wick signal on changing displacement, common centered covariance.
    for c in [F(3,7),F(0),F(-12,5)]:
        for k in out[2]:
            for l in out[2]:
                def wick(gram):return 2*6*c*c+4*c*gram
                need(wick(k)-wick(l)==4*c*(k-l),'centered contribution')
    return [[str(x) for x in row] for row in out]

def run():
    matched=missed=boundary=0
    for r in range(1,12):
        for N in [1,2,4,6,13]:
            for t in sorted(set([F(0),F(1,16),F(5,4),F(12),F(30)] +
                                [F(r-k,2*(k-1)) for k in range(2,r+1)])):
                # t is occupation times (one plus occupation).
                a=N*t
                b=a+F(N,2)
                lower=ceil((r+2*t)/(1+2*t))
                var_first=r*r*a
                var_trace=r*a
                var_second=r*(r+1)*b
                mean_sq=(var_second-var_first)/r
                R=r*r*mean_sq+var_trace
                T=var_first+r*mean_sq
                if 2*(lower-1)*t==r-lower:boundary+=1
                for k in range(1,r+3):
                    h=min(k,r)
                    exists=(R<=h*T and T<=R)
                    need(exists==(k>=lower),'threshold')
                    ratio=F(T,R)
                    need(ratio*(1-r*mean_sq/T)==var_first/R,'centered A')
                    need((T-r*mean_sq)/(r*r)==a and (R-r*r*mean_sq)/r==a,'trace')
                    need(T/(r*(r+1))==b,'anomalous block')
                    if exists:
                        matched+=1
                        # L has values 0 and R/(r alpha). Verify with units of alpha.
                        p=r*r*mean_sq/R
                        big=R/(r*mean_sq)
                        need(0<p<=1 and big*p==r and big**2*p*mean_sq==R,'radial law')
                        # w=(1-u)/h+u at first coordinate, rest (1-u)/h.
                        if h==1:need(ratio==1,'single weight')
                        else:
                            squared=(h*ratio-1)/(h-1)
                            need(0<=squared<=1,'shape')
                            need((1+(h-1)*squared)/h==ratio,'shape reconstruction')
                    else:
                        missed+=1
                        need((r-k)*b>(r-1)*a and k<r,'whitening')
                        # Check nonisotropic choices of H as an extra control.
                        for spectrum in [[1]*r,[1]+[0]*(r-1),list(range(1,r+1))]:
                            S=sum(spectrum)
                            Q=sum(v*v for v in spectrum)
                            need((r-k)*b*(S*S+Q)>a*(r*S*S-Q),'weighted witness')
    return {'torus_coefficients':lead(),'passed':matched,'excluded':missed,
            'settings_at_threshold':boundary}
def main():
    p=ArgumentParser()
    p.add_argument('--save',type=Path)
    args=p.parse_args()
    d=run()
    if args.save:args.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS variance',d)
if __name__=='__main__':main()
