"""Exact arithmetic for the finite side of Q2.
No physical data or Monte Carlo draws. Python 3.11+, standard library.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as multisets, product
from math import factorial, prod
from pathlib import Path
import argparse, json

def need(condition, why):
    if not condition:
        raise RuntimeError(why)

def rays():
    # None denotes a zero. Integer j denotes i^j, before normalization.
    for a in range(4):
        yield tuple(0 if i==a else None for i in range(4))
    for a,b in combinations(range(4),2):
        for j in range(4):
            yield tuple(0 if i==a else j if i==b else None for i in range(4))
    for j,k in product(range(4),repeat=2):
        for sign in (0,2):
            yield (0,j,k,(j+k+sign)%4)

def check_design(points):
    """Return first failure and number of moments visited. No tolerance."""
    tests=0
    for t in (2,3):
        mono=list(multisets(range(4),t))
        for left,right in product(mono, repeat=2):
            target=(F(factorial(3)*prod(factorial(left.count(i)) for i in range(4)),
                      factorial(3+t)) if left==right else F(0))
            parts=[F(0)]*4
            for p in points:
                if any(p[i] is None for i in left+right):
                    continue
                exponent=sum(p[i] for i in left)-sum(p[i] for i in right)
                parts[exponent%4]+=F(1,(4-p.count(None))**t)
            tests+=1
            if parts[0]-parts[2]!=len(points)*target or parts[1]!=parts[3]:
                return [list(left),list(right)],tests
    return None,tests

def cumulative(a,b):
    # Integrate area by clipping the cross section at alpha=b.
    # Strict inside except for measure-zero lines or endpoints.
    half=F(1,2)
    lo=max(half,1-b)
    stop=max(lo,min(a,b))
    area=(stop-half)**2-(lo-half)**2
    if a>stop:
        area+=(a-stop)*(b-1+(a+stop)/2)
    down=max(0,a-lo)
    up=max(0,min(a,b)-half)
    atom=int(a>half and b>half)
    return down+4*area,atom+8*(down+up)+40*area,atom

weights=(11,-14,26,-14,11)
def radial(a,b,drop=False):
    # The radial integrand is of degree <=4 on each open piece.
    cuts={F(0),F(1)}
    for d in (2*a,2*(1-b),1+a-b):
        if d>1:
            cuts.add(1/d)
    answer=F(0)
    for left,right in zip(sorted(cuts),sorted(cuts)[1:]):
        for i,w in enumerate(weights,1):
            z=left+(right-left)*i/6
            _,g,atom=cumulative(z*a,1-z+z*b)
            answer+=w*(right-left)*3*z*z*(g-drop*atom)/20
    return answer

def cap_examples():
    for k in range(6):
        need(sum(w*F(i,6)**k for i,w in enumerate(weights,1))/20==F(1,k+1),'quadrature')
    cnt=0
    for a,b in product([F(i,24) for i in range(25)],repeat=2):
        f=cumulative(a,b)[0]
        s=max(F(0),a+b-1)
        need(f+cumulative(b,a)[0]==s+2*s*s,('exchange',a,b))
        need(radial(a,b)==6*f,('transport',a,b))
        cnt+=1
    need(cumulative(F(1),F(1))[:2]==(F(3,2),19),'mass')
    need(radial(F(1),F(1),True)!=9,'missing atom')
    return cnt

def alphabets():
    ans=[]
    for d,c,m,f,blocks in ((3,15,18,(F(1,15)+F(4,225))/F(3,2),16),
                           (4,60,38,F(1,19),32)):
        lam=m*f/c
        need(lam=={3:F(76,1125),4:F(1,30)}[d],'reserve')
        fail=1-d*(1-lam)/m
        need(fail**blocks<=lam<fail**(blocks-1),'integer block cutoff')
        keep=(1-lam)/(1-fail**blocks)
        need(0<keep<=1 and keep*(1-fail**blocks)+lam==1,'mixture')
        letters=c+d*blocks
        ans.append(dict(d=d,letters=letters,blocks=blocks,fallback=str(lam),
                   miss=str(fail**blocks),bits=(letters-1).bit_length()))
    return ans

def flag():
    # Coefficients of the polynomial gap in the qutrit spread proof.
    a=F(1,64)+F(4,33)-F(1,400)
    b=F(2,64)-F(4,33)-F(1,3000)
    c=F(1,64)-F(1,90000)
    disc=b*b-4*a*c
    need(a>0 and disc<0 and -b/(2*a)==F(11919,35465),'quadratic')
    checked=0
    for t,z in product([F(i,320) for i in range(321)],(F(29,31),F(30,31),F(1))):
        raw=(32*t-1)/31
        beta=max(0,raw)/z
        mid=31*beta/33
        left,right=2*t-beta,mid+2*(1-t)/33
        coupling2=4*t*(1-t)/33
        det=left*right-coupling2
        need(det==mid*(2*raw-beta) and min(det,left,right)>=0,'positive')
        need((left-mid)*(right-mid)-coupling2<=0,'middle')
        need((left-right)**2+4*coupling2<((1+t)/4)**2,'oscillation')
        checked+=1
    return dict(discriminant=str(disc),spread_cases=checked,chart_cap=16*32**2,
                labels=16*32**2*64)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',type=Path)
    args=parser.parse_args()
    points=list(rays())
    need(len(set(points))==len(points)==60,'count')
    bad,n=check_design(points)
    need(bad is None and n==500,('not a design',bad))
    damaged=check_design(points[1:])[0]
    need(damaged is not None,'one ray deleted')
    result=dict(moments=n,deleted_ray_first_mismatch=damaged,threshold_pairs=cap_examples(),
                missing_atom_rejected=True,alphabets=alphabets(),flag=flag())
    need(result['flag']['labels']==2**20,'bits')
    if args.save:
        args.save.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('PASS 500 design moments, 625 radial identities, finite alphabets and spread controls')
if __name__=='__main__':
    main()
