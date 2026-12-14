"""Recompute the Q10 measurement from the 16 signed-helicity amplitudes.
The common integer amplitude denominator after changing basis is 8D.
"""
from argparse import ArgumentParser
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import json

def need(b,m):
    if not b:raise RuntimeError(m)
def score(x,y,d):
    need(x*x+y*y==d*d and d>0,'phase')
    signs=list(product([1,-1],repeat=2))
    # (L,R)=(++,+-,-+,--), in that order, for each label.
    rows=[(0,1,1,0),(1,0,0,1),(0,1,-1,0),(1,0,0,-1)]
    # Check code vectors under reversal and simultaneous helicity flips.
    for p in rows[:2]:
        need(all(p[j]==p[signs.index((v,u))]==p[signs.index((-u,-v))]
                 for j,(u,v) in enumerate(signs)),'symmetry')
    def entry(a,b):
        r=i=0
        for (u,v),f in zip(signs,rows[a]):
            for (l,m),g in zip(signs,rows[b]):
                e=(u+l)*(v+m)//4
                r+=f*g*(x if e else d)
                i+=f*g*e*y
        return (r,i)
    def dot(z,w):return z[0]*w[0]+z[1]*w[1]
    mat=[[entry(i,j) for j in range(4)] for i in range(4)]
    total=(8*d)**2
    need(sum(dot(t,t) for row in mat for t in row)==total,'unit norm')
    need(not any(dot(mat[i][j],mat[i][j]) for i,j in product(range(4),repeat=2)
                 if (i<2)!=(j<2)),'asymmetric leakage')
    a,b=mat[0][:2]
    c,h=mat[1][:2]
    twice=dot(a,a)+dot(h,h)-2*dot(b,c)
    need(4*d*twice==(x-d)*total,'unconditioned witness')
    even=sum(dot(z,z) for z in (a,b,c,h))
    if x==-d:
        # Coefficients of 1 and sqrt(2) in the CHSH mean.
        fixed=2*(total-even)
        xx=2*(dot(a,h)+dot(b,c))
        zz=dot(a,a)-dot(b,b)-dot(c,c)+dot(h,h)
        need(fixed==total and xx-zz==total,'all outcomes')
    return F(twice,2*total),F(even,total)
def compute():
    # All rational directions from this bounded stereographic grid.
    phases={F(a,b) for a in range(-45,46) for b in range(1,46)}
    data=[score(t.denominator**2-t.numerator**2,2*t.denominator*t.numerator,
                t.denominator**2+t.numerator**2) for t in sorted(phases)]
    data.append(score(-1,0,1))
    need(sum(w<0 for w,p in data)==len(data)-1,'null condition')
    need(min(data)==(F(-1,4),F(1,2)) and max(data)==(F(0),F(1)),'range')
    # The local sign assignments for four binary settings are exhaustive.
    vals=[a*(b+d)+c*(b-d) for a,c,b,d in product([1,-1],repeat=4)]
    need(set(vals)=={-2,2},'binary benchmark')
    return dict(phases=len(data),negative=len(data)-1,scan_min='-1/4',
                chsh_at_minus_one='1 + sqrt(2)',excluded_outcomes=0)
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    d=compute()
    if a.save:a.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS paired',d)
if __name__=='__main__':main()
