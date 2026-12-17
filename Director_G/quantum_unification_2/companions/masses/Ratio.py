from pathlib import Path
from fractions import Fraction as F
import hashlib,json
def check(cond):
    if not cond: raise ArithmeticError
d=Path(__file__).resolve().parent
src=json.loads((d/'Registers.json').read_text())['AllA']
v=src["received"]
check(src["compared"] and hashlib.sha256(v.encode()).hexdigest()==src["expected"])
w={k:F(x) for row in v.splitlines() for k,x in [row.split('=')]}
a,b=w['J']+w['T'], w['V']+w['W']
inv1,inv2=w['U'],w['X']
check(inv1==F(2959,100)+F(19,6)*w['J']+3*w['T'])
check(inv2==F(2959,100)+F(19,6)*w['V']-F(11,3)*w['W'])
out=d/'EXPB/v2'
facts=json.loads((out/'bounds.json').read_text())
r=(out/'bounds.serial').read_bytes()
check(hashlib.sha256(r).hexdigest()==facts["serial"])
lines=[row for row in r.decode().splitlines() if row.startswith("EXPB ")]
check(lines==facts["payload"])
def exp(n,y):
    i,p,q,v,a,b,s=map(int,lines[n].split()[1:])
    check(i==n and v==0 and F(p,q)==y)
    return F(a*2**s,1<<57),F(b*2**s,1<<57)
l,h=exp(3,a)
s,t=exp(6,b)
lo=(s/h)**4*(inv2/inv1)**2
hi=(t/l)**4*(inv2/inv1)**2
from flint import arb,ctx
ctx.prec=160
def A(x):return arb(x.numerator)/x.denominator
y=(8*arb.pi()*A(b-a)).exp()*A(inv2/inv1)**2
check(A(lo)<y<A(hi))
print(a,b,inv1,inv2)
print(y,1/y)
print("tau2/tau1 e18",int(10**18*lo),int(10**18*hi)+1,"inverse e10",int(10**10/hi),int(10**10/lo)+1)
print("restoring shift in relative vector normalization",1/y.root(4))
