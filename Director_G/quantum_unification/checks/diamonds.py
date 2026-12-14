"""Q5. Infinite Gram bounds for free fields on two equal double cones.
Standard library. No solver, floating root estimate or field cutoff is trusted.
The lists below are *proposals*. Every interval must pass both sign tests.
"""
from math import comb, factorial, isqrt, lcm, ceil
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import argparse, json

# Key L means r=1/L, with L=0 reserved for the scaling limit.
# Enclose each first crossing within two units of its listed value (1e-12).
unit=10**12
claims={
    0:[601206389424,957926492552,1307061777412,1652200863565],
    2:[562894330226,844315469396,1113679329989],
    3:[585593013876,907861960050,1220343738404],
    5:[595829116067,939932232258,1275550529119],
    8:[599137747645,950898493207,1294702464248,1634321759175,1971337684550],
   16:[600693028891,956169485847,1303965359124]}
scale=10**26

def need(condition, failure):
    if not condition:raise ArithmeticError(failure)

def interval(L,h):
    x=claims[L][h-1]
    return F(x-2,unit),F(x+2,unit)

def convolution(p,q):
    a=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x:
            for j,y in enumerate(q):
                a[i+j]+=x*y
    return a

@lru_cache(None)
def bern(n):
    # Coefficients of t/(exp(t)-1)
    if n==0:return F(1)
    return -sum(comb(n+1,k)*bern(k) for k in range(n))/(n+1)

def moments(A,R,n):
    """D^(k+1) g_k for k>=1, A=aD, R=rD. g0 by principal value.
    The two tails about 0 and A give Bose and Fermi contributions.
    """
    tails=[F(0)]*(n+1)
    for k in range(1,n+1,2):
        tails[k]=2*(-1)**((k-1)//2)*bern(k+1)*R**(k+1)/(k+1)
    g=[]
    for k in range(n+1):
        v=F(2*A**(k+1),k+1)+tails[k]
        v+=sum(comb(k,j)*A**(k-j)*(1-F(1,2**j))*tails[j]
               for j in range(1,k+1,2))
        g.append(v)
    return g

def coefficients(h,L,a,n):
    # D common frequency denominator. Polynomials use xD as their variable.
    D=lcm(a.denominator,L or 1)
    R=D//L if L else 0
    A=int(a*D)
    g=moments(A,R,2*h-1+2*(n-1))
    den=lcm(*(s.denominator for s in g))
    G=[int(s*den) for s in g]
    w=[0,1]
    for j in range(1,h):
        w=convolution(w,[(j*R)**2,0,1])
    s=[2**(2*h-1)*sum(t*y for t,y in zip(w,G[j:])) for j in range(2*n-1)]
    # Separate check of the first entry by Barnes' beta integral.
    check=den
    for j in range(h):
        check*=4*A*A+((2*j+1)*R)**2
    need(2*h*s[0]==check,('Barnes',h,L,a))
    z=[[1],[0,2]]
    for j in range(1,n-1):
        x=[0]+[2*c for c in z[j]]
        for k,c in enumerate(z[j-1]):
            x[k]-=R**2*j*(2*h+j-1)*c
        z.append(x)
    # The normalized matrix entry is M_ij /(den D^(2h+i+j) sqrt(d_i d_j)).
    M=[[sum(y*c for y,c in zip(s,convolution(z[i],z[j])))
        for j in range(i+1)] for i in range(n)]
    d=[factorial(i)*factorial(i+2*h-1) for i in range(n)]
    return M,den,D,d

def remainder(h,L,a,n):
    if not L:
        ratio=(2*a)**2/((n+1)*(n+2*h))
        first=(2*a)**(2*h+2*n)/((2*h+2*n)*factorial(n)*factorial(n+2*h-1))
    else:
        q=F(1,L*L)
        ratio=q*F(2*h+n,n+1)
        # (1-tanh(pi*a*L))^-1 <= exp(2*pi*a*L) < 2^(10*a*L)
        first=2*h*q**(h+n)*comb(2*h+n-1,n)*2**ceil(10*a*L)
    return first/(1-ratio) if ratio<1 else F(10)

def neg_index(M):
    """Signs of leading principal minors by symmetric Bareiss elimination."""
    n=len(M)
    last=1
    cnt=0
    for k in range(n):
        p=M[k][k]
        need(p,('zero leading minor',k))
        cnt+=int((p<0)!=(last<0))
        for i in range(k+1,n):
            b=M[i][k]
            for j in range(k+1,i+1):
                q,r=divmod(M[i][j]*p-b*M[j][k],last)
                need(not r,'inexact elimination')
                M[i][j]=q
        last=p
    return cnt

def certify(h,L,a,expect):
    n=6
    while remainder(h,L,a,n)>F(1,10**16):
        n+=1
        need(n<=100,'unmet tail tolerance')
    tau=remainder(h,L,a,n)
    M,den,D,d=coefficients(h,L,a,n)
    # Congruence by sqrt(d_i)/floor(sqrt(d_i)) in [1,2). Only
    # downward-rounded integers are used in the two order comparisons.
    roots=[isqrt(v) for v in d]
    diag=[scale*v//(z*z) for v,z in zip(d,roots)]
    A=[[scale*x//(den*D**(2*h+i+j)*roots[i]*roots[j])
        for j,x in enumerate(row)] for i,row in enumerate(M)]
    counts=[]
    for guard in (-n-1-ceil(4*tau*scale),n+1):
        counts.append(neg_index([[(diag[i]+guard if i==j else 0)-x
                                   for j,x in enumerate(row)] for i,row in enumerate(A)]))
    need(counts==[expect,expect],('Gram crossing',h,L,str(a),n,counts,expect))
    return n

def pi_box():
    def atan(d):
        f=sum(F((-1)**j,d**(2*j+1)*(2*j+1)) for j in range(32))
        return f,f+F(1,65*d**65)
    a,b=atan(5)
    c,d=atan(239)
    return 16*a-4*d,16*b-4*c

def fixed(v,k=90):
    return F((v*10**k).__floor__(),10**k)

def up(v,k=90):return -fixed(-v,k)

def expminus(x):
    """Taylor enclosure with squaring and outward rounding."""
    need(0<x<256,('exp range',str(x)))
    lo=fixed(x/256,33)
    hi=up(x/256,33)
    l=u=F(1)
    for k in range(40,0,-1):
        l,u=1-hi*u/k,1-lo*l/k
    l=fixed(l-F(1,factorial(41)),132)
    u=up(u,132)
    for _ in range(8):
        l,u=fixed(l*l,132),up(u*u,132)
    need(0<l<=u<F(1,100),'exponential bounds')
    return l,u

def logpair(L,p):
    """Natural log coth(pi L a) for a in an interval."""
    l,u=pi_box()
    low=expminus(2*u*L*p[1])[0]
    high=expminus(2*l*L*p[0])[1]
    def approx(x):
        return sum(2*x**(2*j+1)/(2*j+1) for j in range(9))
    return fixed(approx(low)),up(approx(high)+2*high**19/(19*(1-high**2)))

def display(x,k=10):
    a,b=x
    need(a>0 and a<=b,'positive interval')
    n=0
    while a<10**k:
        a*=10
        b*=10
        n+=1
    return [str(a.__floor__())+'e-'+str(n),str(b.__ceil__())+'e-'+str(n)]

def all_modes(spin):
    # At L=8 bound the *sum*, even if infinitely many kernels contribute.
    # Count the first mode in the first two weights. Bound all other terms
    # by a common onset and the trace of the omitted cross covariance.
    L=8
    h=spin+1
    mult=lambda k:(1 if not spin else 2)*(2*k-1)
    p=[interval(L,h+j) for j in range(3)]
    a=p[2][0]
    for j in (0,1):
        need(p[j][0]+F(73,100)>a,'other roots must be later')
    top=[logpair(L,t) for t in p[:2]]
    leading=[sum(mult(h+j)*top[j][i] for j in (0,1)) for i in (0,1)]
    # For k+j>=B: m_k<=4k, Tr C_kj <= 2k(4q)^(k+j).
    B=52
    rank=sum(mult(k)*(B-k) for k in range(h,B))
    tail=8*B**3*F(1,16)**B/(1-F(B+1,B)**3/16)
    # After the first 'rank' terms the integrated tail is <= 2*tail,
    # since every contributing lambda is >1/2.
    allowance=rank*logpair(L,(a,a))[1]+2*tail
    need(allowance<leading[0]*F(1,10**8),'total too wide')
    return {'s':spin,'rank':rank,'trace_tail':str(tail),
            'log_negativity':display((leading[0],leading[1]+allowance),8),
            'higher_terms_at_most':display((allowance,allowance),4)[1]}

def run():
    pi=pi_box()
    need(3<pi[0]<pi[1]<F(22,7),'pi')
    pairs=[]
    for L,items in claims.items():
        for h in range(1,len(items)+1):
            p=interval(L,h)
            ns=[certify(h,L,a,i) for i,a in enumerate(p)]
            row={'L':L,'h':h,'a':list(map(str,p)),'sizes':ns}
            if not L:row['rate']=display((2*pi[0]*p[0],2*pi[1]*p[1]))
            else:row['first_log']=display(logpair(L,p))
            if L==8 and h<5:
                row['later_check_size']=certify(h,8,p[0]+F(73,100),1)
            pairs.append(row)
    totals=[all_modes(s) for s in (0,1,2)]
    return {'interpretation':'L=0 means the limit. Otherwise r=1/L. Natural logarithms.',
            'first':pairs,'d=65/8':totals}

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--save',type=Path)
    args=cli.parse_args()
    d=run()
    if args.save:args.save.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q5 Gram pencils:',len(d['first']),'certified brackets, all modes at d=65/8:',
          [v['log_negativity'] for v in d['d=65/8']])
