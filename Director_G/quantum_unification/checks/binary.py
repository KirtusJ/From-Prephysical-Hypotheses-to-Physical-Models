"""Q6. Square binary grids. Exact Gram tests, with a negative control.
No floating point, LAPACK or arbitrary precision package required.
"""
from fractions import Fraction as F
from math import factorial as fac,isqrt
from functools import lru_cache
from pathlib import Path
import argparse,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diamonds import neg_index,display

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def expbox(x):
    need(0<=x<60,'range')
    # 10,000 digit intermediates are unnecessary. Round only outside the sum.
    d=10**86
    a=x.numerator
    b=x.denominator
    n=215
    top=1
    bot=1
    for j in range(n,0,-1):
        top=a*top+j*b*bot
        bot*=j*b
    lo=top*d//bot
    extra=x**(n+1)/fac(n+1)/(1-x/(n+2))
    return F(lo,d),F(lo+2+int(d*extra),d)
def one(x):
    y=F(200001,100000)*x*x
    a,b=expbox(y)
    lo=10**80//b
    need(lo==10**80//a and lo>0,'one-coordinate tilt')
    return lo

def test(H,g,m,J,q,bad):
    half=[(a,one(a*g)) for a in range(1,H,2)]
    lo,hi=[2*sum(v*expbox(g*g*a*a)[i] for a,v in half) for i in (0,1)]
    nlo,nhi=[2*sum(v*g*g*a*a*expbox(g*g*a*a)[i] for a,v in half) for i in (0,1)]
    N=2*nlo/hi,2*nhi/lo
    need(N[1]<1,'budget')
    z0,z1=lo**2,hi**2
    orbits=[(x,y,v*w*(4 if x==y else 8)) for x,v in half for y,w in half if y<=x]
    # One representative per dihedral orbit.
    @lru_cache(None)
    def pow4(x,y,k):
        if not k:return 1,0
        r,s=pow4(x,y,k-1)
        a=x**4-6*x*x*y*y+y**4
        b=4*x*y*(x*x-y*y)
        return r*a-s*b,r*b+s*a
    @lru_cache(None)
    def table(d,k):
        return sum(v*(x*x+y*y)**k*pow4(x,y,d)[0] for x,y,v in orbits)
    def moment(a,b):
        need((a-b)%4==0,'quarter-turn block')
        return table(abs(a-b)//4,min(a,b))
    def rk(j):return g**(2*j)*moment(j,j)
    def rho(j):return rk(j)/fac(j)
    def gram(A,s,r):
        i,k=s
        j,l=r
        # Unnormalised columns xi^i conj(xi)^k, k=0 or 1, xi=z/g.
        ans=moment(i+l,j+k)
        if k and l:ans-=A*moment(i,j)
        return ans
    def count(target,shift):
        A=(target/g)**2
        totals=[]
        for h in range(4):
            rows=[(j,0) for j in range(h,m,4)]+[(j,1) for j in range((h+1)%4,J+1,4)]
            n=len(rows)
            # Diagonal power-of-two congruence, integer roundoff enclosed by ±n I.
            scalings=[1<<(moment(j+k,j+k).bit_length()//2) for j,k in rows]
            P=[]
            for i,s in enumerate(rows):
                row=[(gram(A,s,r)*2**132)//(scalings[i]*scalings[j])
                     for j,r in enumerate(rows[:i+1])]
                row[i]+=shift*n
                P.append(row)
            totals.append(neg_index(P))
        return totals
    ok=count(q,-1)
    alt=count(bad,1)
    need(not any(ok) and any(alt),('Gram bracket',H,ok,alt))
    f=2*(H-1)**2*g*g
    need(f<m+1,'tail')
    p=rho(m)/z0/(1-f/(m+1))
    ps=sum(rho(j) for j in range(J+1))
    bs=sum((rk(j+1)-2*j*rk(j)+(j*j*rk(j-1) if j else 0))/fac(j) for j in range(J+1))
    e=1-ps/z1
    v=1-bs/z1
    need(0<e<1 and 0<v<1,'discarded components')
    eps=F(1+isqrt((e*v*10**32)//1),10**16)
    need(e*v<eps**2,('amplitude',display((e,e)),display((v,v))))
    s=q*ps/z1-eps,q*ps/z0+eps
    b=q*q*ps/z1,q*q*ps/z0+v
    # Small-pair overlap using n<=6 delta and both absolute errors <=1e-4 delta.
    d0=s[0]**2+12*min(0,s[0]**2-b[1])-F('.0004')-2*10**28*p
    need(d0>F('.4916' if H==16 else '.4995'),'no guarantee')
    need(F('.7019')<s[0] and p<F('2e-33' if H==16 else '2e-37'),'grid quality')
    return {'bits':2*(H.bit_length()-1),'count':H**2,'grid_step':str(2*g),
        'tilt_numerators':[str(w) for _,w in half],
        'm':m,'J':J,'raw_cost':display(N),'amplitude':str(q),'blocked':str(bad),
        'lower_gram_neg':ok,'upper_adverse_gram_neg':alt,
        'false_upper':display((p,p),6)[1],'s':display(s,8),'b':display(b,8),
        'min_score_over_delta':display((d0,d0),6)[0]}

def run():
    return [test(16,F(11,40),96,17,F('.702'),F('.703')),
            test(32,F(1,6),116,26,F('.70710'),F('.70711'))]
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--save',type=Path)
    args=cli.parse_args()
    record=run()
    if args.save:args.save.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q6 binary pulses, lower Bell excess per delta',*[r['min_score_over_delta'] for r in record])
