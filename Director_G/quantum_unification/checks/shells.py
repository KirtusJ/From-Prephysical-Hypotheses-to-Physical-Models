"""Exact planar shell tests, including a failure of chord uniqueness in 3D.
No solver or floating-point angle comparison. For small shells combine
positive elementary balances and check every subset, independent of the
semicircle argument used for the closed count.
"""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement
from math import isqrt,comb
from argparse import ArgumentParser
from pathlib import Path
import json
def need(p,s):
    if not p:raise RuntimeError(s)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def angle(k):
    a,b=k
    return a*a-b*b,2*a*b
def supports(Q):
    order=len(Q)
    good={0}
    for mask in range(1,1<<order):
        if mask.bit_count() not in (2,3):continue
        w=[Q[j] for j in range(order) if mask>>j&1]
        if len(w)==2:
            if w[0][0]+w[1][0] or w[0][1]+w[1][1]:continue
        else:
            a,b,c=w
            x,y,z=det(b,c),det(c,a),det(a,b)
            if x*y<=0 or x*z<=0:continue
            need(all(x*a[i]+y*b[i]+z*c[i]==0 for i in [0,1]),'balance')
        good.update({s|mask for s in good})
    return Counter(m.bit_count() for m in good if m)
def classes(M):
    return {tuple(sorted((abs(x),abs(y)))) for x,y in M}
def test():
    bound=15625
    by=defaultdict(list)
    for a in range(1,isqrt(bound)+1):
        for b in range(isqrt(bound-a*a)+1):
            by[a*a+b*b].extend([(a,b),(-b,a)])
    nsum=total=n_ok=0
    hist=Counter()
    select={}
    for c,M in sorted(by.items()):
        j=len(M)//2
        hist[j]+=1
        Q=list(map(angle,M))
        need(len(set(Q))==2*j and all(a*a+b*b==c*c for a,b in Q),c)
        signed=M+[(-a,-b) for a,b in M]
        sums=Counter((a+x,b+y) for (a,b),(x,y) in combinations_with_replacement(signed,2))
        need(sums.pop((0,0))==len(M) and max(sums.values())==1,'chord')
        nsum+=len(sums)
        fixed=int(isqrt(c)**2==c or 2*isqrt(c//2)**2==c)
        need(2*len(classes(M))==j+fixed,'signed permutations')
        if c<=625:
            observed=supports(Q)
            expected=Counter({2:j})
            for p in range(3,2*j+1):
                expected[p]=comb(2*j,p)-2*j*comb(j,p-1)
            need(observed==expected,(c,observed,expected))
            total+=2**(2*j)-1
            n_ok+=sum(observed.values())
            if c in [1,5,25,65,325,625]:
                select[str(c)]={'J':j,'classes4':len(classes(M)),
                                  'supports':{str(k):v for k,v in sorted(observed.items())}}
    need(select['25']['supports']=={'2':3,'3':2,'4':9,'5':6,'6':1},'shell 25')
    # The same planar metric may use four, six, or more active fields.
    m=[(5,0),(3,4),(3,-4)]
    need([sum(weight*k[a]*k[b] for k,weight in zip(m,[14,25,25]))
          for a,b in [(0,0),(0,1),(1,1)]]==[800,0,800],'six dimensions')
    points=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1)]
    need(all(sum(b*b for b in p)==2 for p in points),'spatial sphere')
    need(len(set(points))==4 and all(points[0][i]+points[1][i]==points[2][i]+points[3][i]
                                    for i in range(3)),'chord adverse')
    return {'bound':bound,'represented':len(by),'max_J':max(hist),
            'histogram_J':{str(k):v for k,v in sorted(hist.items())},'nonzero_sums':nsum,
            'small_limit':625,'nonempty_subsets':total,'feasible':n_ok,
            'shells':select,'spatial_collision':points}
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=test()
    if args.save:args.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS planar modes',d['represented'],d['nonzero_sums'],d['nonempty_subsets'],d['feasible'])
if __name__=='__main__':main()
