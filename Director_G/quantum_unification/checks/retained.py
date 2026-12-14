"""Independent enclosures for the asymptotic response in Q7.
Evaluate the direct power series and a bounded exponential by integer arithmetic.
Inputs and rational bounds use no math library or guest approximations.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
S=10**48
def need(b,d):
    if not b:raise RuntimeError(d)
def cup(a,b):
    need(b>0 and a>=0,'nonnegative quotient')
    return (a+b-1)//b

def series(b):
    """Scale 2 sum_{n>=0} (b/(b+2))^n/(2n+1) by S."""
    need(0<=b<=1024,'supported budget')
    x=b/(b+2)
    p,q=x.numerator,x.denominator
    t=T=S
    l=u=0
    for n in range(65000):
        l+=2*t//(2*n+1)
        u+=cup(2*T,2*n+1)
        t=t*p//q
        T=cup(T*p,q)
        tail=cup(2*T*q,(q-p)*(2*n+3))
        if tail<10**9:
            need(2*S<=l<=u+tail<10*S and u+tail-l<10**10,'series')
            return l,u+tail
    raise RuntimeError('term budget')

def exponential(l,u):
    """Scale exp(a) by S when a*S is in [l,u]."""
    need(0<=l<=u<=10*S,'exponential domain')
    t=T=a=A=S
    for k in range(1,161):
        t=t*l//(k*S)
        T=cup(T*u,k*S)
        a+=t
        A+=T
    # Next ratio and all following are <1/2.
    need(0<T<4 and a<=A and A+T-a<10**15,'exponential precision')
    return a,A+T

def response(b):
    l,u=series(b)
    x,y=exponential(l,u)
    blo,bhi=F(2*S,y),F(2*S,x)
    if b:
        # 1/E[1/(b+W)] - b = b*A/(b+2-A), A = 2 atanh(theta)/theta.
        qlo=b*l/((b+2)*S-l)
        qhi=b*u/((b+2)*S-u)
    else:qlo=qhi=F(3)
    rl,rh=blo*(b+qlo),bhi*(b+qhi)
    need(2<qlo<=qhi and 0<rl<=rh<=1,'shape')
    return {'R':(b*blo,b*bhi),'Q':(qlo,qhi),'rho':(rl,rh),'beta':(blo,bhi)}

def side(grid,percent):
    lo,hi=response(F(grid,100000))['R']
    p=F(percent,100)
    need(hi<p or lo>p,('uncertain',grid,percent))
    return lo>p

def interval(pair):
    l,h=pair
    u=l*10**12
    v=h*10**12
    z=[u.numerator//u.denominator,cup(v.numerator,v.denominator)]
    need(z[0]<=z[1]<=z[0]+1,'display precision')
    return z

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    values=['0','1/100','1/10','1','3','5','10','100']
    rows={k:{n:interval(pair) for n,pair in response(F(k)).items()} for k in values}
    data={'denominator':10**12,'asymptotic':rows}
    need(rows['0']['Q']==[3*10**12]*2 and rows['1']['R'][0]==204356183853,'values')
    need(rows['10']['R'][1]<rows['100']['R'][0]<10**12,'large budgets')
    if args.save:args.save.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q7 response,',len(rows),'budgets, Q, rho and beta by series')
if __name__=='__main__':main()
