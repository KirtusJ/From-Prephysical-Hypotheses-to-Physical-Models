"""Normal-coordinate kinetic difference on the bare free vacuum.
Form p H (1-P) H p with momentum fixed and both polarizations using
multiplication and differentiation in b=a†/sqrt(|n|).
All contractions happen by applying the operators, with integer weights.
No use of a Wick table to build the outgoing vectors.
"""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import lcm,prod,factorial
from pathlib import Path
from argparse import ArgumentParser
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'guest'))
from check_edge import column

def need(b,why):
    if not b:raise RuntimeError(why)

def compute(k):
    modes=range(1-2*k,2*k,2)
    D=lcm(*modes)**2
    right=defaultdict(Counter)
    # H(z)p has j component z_a^2 p_j - z_j z_a p_a, a=1-j.
    # i*P identifies one momentum factor. For a harmonic outside
    # the band no two internal labels can contract.
    for u,v,w in product(modes,repeat=3):
        if abs(u+v+w)<2*k:continue
        for j in (0,1):
            a=1-j
            key=(u+v+w,j)
            right[key][tuple(sorted(((j,u),(a,v),(a,w))))]+=abs(u)-abs(w)
    result=defaultdict(int)
    for (h,j),src in right.items():
        a=1-j
        for u,v in product(modes,repeat=2):
            w=-h-u-v
            if w not in modes:continue
            for s,t,r in product((1,-1),repeat=3):
                # Sign is reversed for a momentum annihilator. Both
                # occurrences of i give the common minus sign.
                diff=[];plus=[];den=1
                for n,l,b in ((u,s,j),(v,t,a),(w,r,a)):
                    if l==1:plus.append((b,n))
                    else:
                        diff.append((b,-n))
                        den*=abs(n)
                coeff=(r*abs(w)-s*abs(u))*D
                need(coeff%den==0,'common denominator')
                if coeff==0:continue
                for ket,z in src.items():
                    if not z:continue
                    f=z*(coeff//den)
                    left=list(ket)
                    for mode in diff:
                        if mode not in left:break
                        f*=left.count(mode)
                        left.remove(mode)
                    else:
                        result[tuple(sorted(left+plus))]+=f
    def weight(modes):
        return F(prod(factorial(v) for v in Counter(modes).values()),prod(abs(n) for _,n in modes))
    exp=sum(weight(w)*z*z for v in right.values() for w,z in v.items())
    need(F(result[()],D)==exp,'positivity or scalar')
    norm=Counter()
    terms=Counter()
    dist=F(0)
    for r in range(1,2*k,2):
        z=column(k,r)[3]
        for j in (0,1):
            v=F(result[((j,-r),(j,r))],D)
            need(v==2*z,'vacuum to pair, including ordering')
            dist+=((v/(12*k*k)-1)/r)**2
    for w,f in result.items():
        if not f or not w:continue
        need(sum(n for j,n in w)==0 and len(w) in (2,4,6),'sector or translation')
        norm[len(w)]+=weight(w)*F(f,12*k*k*D)**2
        terms[len(w)]+=1
    need(terms[2]<=2*k and (k!=1 or not terms),'two-leg support')
    def dec(v):
        return int(v*10**9)
    return [k,*[terms[i] for i in (2,4,6)],dec(dist),dec(norm[4]),dec(norm[6])]
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    rows=[compute(k) for k in range(1,9)]
    data=dict(columns=['K','pairs','quartets','sextets','squared_pair_error','quartet_norm_squared','sextet_norm_squared'],
              units='last three values rounded down at 10^-9 for 8 ell^2 pHRHp/(12 K^2), vacuum scalar removed, target Q_K',
              rows=rows)
    if a.save:a.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS ordered operator',rows[0],rows[-1])
if __name__=='__main__':main()
