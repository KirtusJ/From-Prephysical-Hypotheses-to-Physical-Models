"""Q6. Non-nested angular grids with a single correction ring.
Rational check in the radial Fourier decomposition. No BLAS or RNG.
"""
from fractions import Fraction as F
from math import factorial as fac,isqrt
from pathlib import Path
import json,argparse

def need(c,m):
    if not c:raise ArithmeticError(m)
def lowerroot(x):
    return F(isqrt(x.numerator*10**90//x.denominator),10**45)
def expo(x):
    y=sum(x**j/fac(j) for j in range(110))
    return y,y+x**110/fac(110)/(1-x/111)
def bracket(lo,hi):
    need(0<lo<=hi,'positive')
    r=1
    while lo*r<10**9:r*=10
    return [str(lo*r//1)+'/'+str(r),str(hi*r//1+1)+'/'+str(r)]

def run():
    # Each inner ring uses P angles, the exterior ring uses M angles.
    # The tilted masses include the entire angular average.
    P,M,J=26,111,2
    t=[F(1,4),F(9,4),F(9)]
    w=[F(7,10),F(1,25),F(1,10**8)]
    def mom(k):return sum(a*x**k for a,x in zip(w,t))
    def coef(j):return mom(j)/fac(j)
    def norm(j):return mom(j)/mom(j-1) if j else F()
    lo,hi=[sum(a*expo(x)[i] for a,x in zip(w,t)) for i in range(2)]
    N0,N1=[sum(x*a*expo(x)[i] for a,x in zip(w,t))/z for i,z in [(0,hi),(1,lo)]]
    need(N1<1,'energy')
    # All coefficients below use the unnormalised measure.
    # Omit the common 1/sqrt(j!) when specifying the correction.
    totals=[]
    slots={}
    gain=F()
    low=F()
    flip=F()
    wrong=F()
    for j in range(J+1):
        r=norm(j)
        v=(mom(j+1)-r*mom(j))/fac(j)
        need(v>0,'residual')
        correction={}
        for k in range(J+1,M-1):
            if (k-j+1)%P:continue
            need((k+1-j)%2==0 and k not in slots,'collision')
            slots[k]=j
            b=sum(a*x**((j+k-1)//2)*(x-r) for x,a in zip(t[:2],w[:2]))
            correction[k]=-b/(w[2]*t[2]**(k//2)) # exterior amplitude, divided by 3 if k odd in next step
            if k%2:correction[k]/=3
        cost=sum(w[2]*a*a for a in correction.values())/fac(j)
        need(cost<v/100,'large exterior adjustment')
        for k in range(M-1):
            inner=F()
            if (k-j+1)%P==0:
                inner=sum(w[i]*t[i]**((k+j-1)//2)*(t[i]-r) for i in (0,1))
            outer=F()
            if (k-j+1)%M==0:
                outer=w[2]*t[2]**((k+j-1)//2)*(t[2]-r)
            y=w[2]*3**k*correction.get(k,0)
            need(inner+outer+y==0,'false transition')
            if k==P-1 and j==0:
                wrong=(inner+outer)**2/(fac(k)*fac(j)*v)
                flip=(inner+outer-y)**2/(fac(k)*fac(j)*(v+cost))
        totals.append(bracket(cost/v,cost/v))
        low+=v*lowerroot(coef(j)/(v+cost))
        gain+=v*v/(v+cost)
    # Ancilla sharing with the ground rows first recurs at k=P.
    a=coef(P)/(lo*(1-t[2]/(P+1)))
    eps=lowerroot(a)+F(1,10**45)
    upper=coef(M-1)/(lo*(1-t[2]/M))
    sl=low/hi-eps
    su=(low+F(1,10**43))/lo+eps
    need(upper<F('1e-72') and wrong/hi>F('1e-25') and flip>3*wrong,'wrong sign control')
    need(sl>F('.44') and su<F('.71'),'response')
    return {'inner_angles':P,'outer_angles':M,'active_corrections':len(slots),
        'mass_cost':bracket(N0,N1),'relative_squared_corrections':totals,
        'max_p':bracket(upper,upper),'no_correction_term':bracket(wrong/hi,wrong/lo),
        'sign_reversed_term':bracket(flip/hi,flip/lo),
        's':bracket(sl,su),'b_low_fields':bracket(gain/hi,gain/lo)}

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--save',type=Path)
    args=cli.parse_args()
    record=run()
    if args.save:args.save.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q6 exterior correction and adverse sign',record['active_corrections'])
