"""Quadratic part of the difference between two density corrections.
Work with length-normalized integrals and real sine/cosine Laplacian
written as sum_n d_n d_{-n} in normalized complex Fourier variables.
"""
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from pathlib import Path
from argparse import ArgumentParser
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'guest'))
from check_edge import column

def need(b,why):
    if not b:raise RuntimeError(why)

def trace(k):
    # Differentiate tr(P H (1-P) H P). Rotate both target
    # components by the same quarter turn before taking the trace.
    labels=range(1-2*k,2*k,2)
    left=Counter()
    total=0
    for i,j,m in product(labels,repeat=3):
        n=-i-j-m
        if n not in labels:continue
        outside=sum(p+i+j not in labels for p in labels)
        if not outside:continue
        for a,b in product(range(2),repeat=2):
            w=((a,i),(b,j),(a,m),(b,n))
            for u,v in permutations(range(4),2):
                if w[u]!=(w[v][0],-w[v][1]):continue
                left[tuple(sorted(z for l,z in enumerate(w) if l!=u and l!=v))]+=outside
                total+=outside
    need(len(left)==2*k,'support')
    rows=[]
    for r in range(1,2*k,2):
        y,x,b,w,_=column(k,r)
        # Two orders of the remaining signed monomial.
        for a in range(2):
            need(left[(a,-r),(a,r)]==24*y,'Laplacian')
        residual=w/F(72)-F(y,12)
        need(residual==(2*x-3*y-r*r*b)/24,'ordering and volume')
        if r==1:need(residual<0,'lowest pair')
        rows.append([k,r,y,str(residual)])
    return total,rows

def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    terms=0
    rows=[]
    for k in range(1,13):
        a,b=trace(k)
        terms+=a
        rows.extend(b)
    neg=sum(F(q[-1])<0 for q in rows)
    pos=sum(F(q[-1])>0 for q in rows)
    need(neg>0 and pos>0,'both signs of the pair residual')
    data=dict(columns=['K','r','Y','residual before division by K^2'],
              ordered_derivatives=terms,negative=neg,positive=pos,rows=rows)
    if args.save:args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS volume',len(rows),'labels',terms,'derivatives',neg,'negative',pos,'positive')
if __name__=='__main__':main()
