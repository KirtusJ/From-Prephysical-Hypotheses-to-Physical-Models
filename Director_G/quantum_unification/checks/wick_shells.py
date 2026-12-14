"""Energy 2n of an integrated homogeneous Wick polynomial acting on
the vacuum, divided by its tensor normalization. This tests the vector
L Omega, not the exponential of L. Exact rational arithmetic throughout.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, comb
from hashlib import sha256
from pathlib import Path
from argparse import ArgumentParser
import json

def need(b,s):
    if not b: raise RuntimeError(s)

def recurrence(legs,cap):
    v=[[F(int(n==0)) for n in range(cap+1)]]
    for j in range(1,legs+1):
        row=[F(0)]
        acc=F(0)
        for n in range(1,cap+1):
            acc+=v[-1][n-1]
            row.append(j*acc/n if n%2==j%2 else F(0))
        v.append(row)
    return v

def shells(v,j):
    return [sum(comb(j,a)*v[a][n]*v[j-a][n] for a in range(1,j))
            for n in range(len(v[0]))]

def momentum(legs,cap,largest=None):
    # Convolve signed labels as integers. Track free energy and
    # total momentum, without counting the number of either sign.
    a={(0,0):F(1)}
    out={}
    for j in range(1,legs+1):
        b=defaultdict(F)
        for (e,p),w in a.items():
            for k in range(1,min(2*cap-e,largest or cap)+1,2):
                for q in (p+k,p-k):
                    if abs(q)+e+k<=2*cap:b[e+k,q]+=w/k
        a=b
        if j%2==0:out[j]=[b[2*n,0] for n in range(cap+1)]
    return out

def band(legs,nmax):
    # Weight by total energy. Cancel the reciprocal of a single leg.
    # The other (j-1) labels fix that leg by the zero momentum test.
    a={0:F(1)}
    o={}
    for j in range(1,legs):
        b=defaultdict(F)
        for p,w in a.items():
            for k in range(1,nmax+1,2):
                b[p+k]+=w/k
                b[p-k]+=w/k
        if j%2==1:
            o[j+1]=(j+1)*sum(w for q,w in b.items() if 1<=abs(q)<=nmax)
        a=b
    return o

def compute():
    legs,cap=8,44
    v=recurrence(legs,cap)
    signed=momentum(legs,cap)
    above=wrong_parity=wrong_multiplicity=0
    rows=[]
    for j in range(2,legs+1,2):
        k=j//2
        norm=sum(comb(k,a)**2*factorial(2*a)*factorial(2*(k-a))
                 for a in range(k+1))
        need(norm==4**k*factorial(k)**2,'real vs circular normalization')
        w=shells(v,j)
        need(w==signed[j],'signed shell weights')
        need(w[0]==0 and w[k]==comb(j,k),'lowest shell')
        for n in range(1,cap+1):
            omit=sum(v[a][n]*v[j-a][n] for a in range(1,j))
            wrong_multiplicity+=omit!=w[n]
            wrong_parity+=bool(w[n] and n%2==0)
            above+=int(w[n]>0)
        rows.append(dict(degree=j,tensor_norm=norm,
             first=[str(t) for t in w[k:k+5]],
             last=str(w[cap]),digest=sha256('|'.join(map(str,w)).encode()).hexdigest()))
    # Avoid truncating energy in the independent band experiment.
    clipped=[]
    for largest in [1,3,5,7,9,11]:
        exact=momentum(legs,legs*largest//2,largest)
        sums=band(legs,largest)
        for j,w in exact.items():
            h=sum(2*n*t for n,t in enumerate(w))
            need(h==sums[j],'cancellation')
            clipped.append([j,largest,str(h)])
    need(above==wrong_multiplicity and wrong_parity>0,'adverse')
    return dict(maximum_half_energy=cap,shells=cap*len(rows),positive=above,
                missed_if_only_odd=wrong_parity,changed_without_choices=wrong_multiplicity,
                rows=rows,weighted=clipped)

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data=compute()
    if args.save:args.save.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Wick shells',data['shells'],'positive',data['positive'],
          'even',data['missed_if_only_odd'],'band sums',len(data['weighted']))
