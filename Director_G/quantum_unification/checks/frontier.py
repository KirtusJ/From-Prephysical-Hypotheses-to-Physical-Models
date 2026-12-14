"""Q7 rational profiles. No eigenvalue solver enters the certificate.
The 145 complex coordinates per profile are integer pairs / 10^11.
All integrals reduce to sums of rational multiples of 1, pi and log(3/2).
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import argparse,sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from retained import response,interval,need

D=10**11
U=10**60

def atan(inv):
    return sum(F((-1)**j,(2*j+1)*inv**(2*j+1)) for j in range(58))

def floors():
    p=(16*atan(5)-4*atan(239))*U
    l=sum(F(2,(2*j+1)*5**(2*j+1)) for j in range(58))*U
    # Machin identity. Alternating remainders and geometric tail < 10^-77.
    err=F(U,10**77)
    for t in (p,l):
        need(t-err>int(t) and t+err<int(t)+1,'transcendental bound')
    return int(p),int(l)

PI,LOG=floors()

class Sum:
    def __init__(self):self.lo=self.hi=0
    def add(self,a,b,c,d):
        # Add (a + b*pi + c*log(3/2))/d, rounding outwards.
        need(d>0,'denominator')
        x=U*a+PI*b+LOG*c
        self.lo+=(x+min(0,b)+min(0,c))//d
        self.hi+=-((-x-max(0,b)-max(0,c))//d)
    def pair(self):
        need(0<self.lo<=self.hi and self.hi-self.lo<10**13,'enclosure')
        return F(self.lo,U),F(self.hi,U)

def corr(x,y):
    a,b,d=x
    p,q,h=y
    return a*p+b*q,a*q-b*p,d*h

def moments(data):
    need(len(data)==145 and all(len(row)==2 and all(type(x) is int and abs(x)<10**14 for x in row)
                                 for row in data),'pulse')
    need(all(sum(z[j] for z in data)==0 for j in (0,1)),'endpoint')
    I=range(-72,73)
    r={i:F(3,2)**i for i in I}
    n={i:r[i].numerator for i in I}
    v={i:r[i].denominator for i in I}
    coef={}
    s={}
    for i,(a,b) in zip(I,data):
        s[i]=a,b,D
        # Residue at pole i*r after dividing the multiplier by 1+t.
        p,q=n[i],v[i]
        coef[i]=(a*p*p-b*p*q,b*p*p+a*p*q,D*(p*p+q*q))
    d=lcm(*(z[2] for z in coef.values()))
    c0=(*[-sum(z[j]*(d//z[2]) for z in coef.values()) for j in (0,1)],d)
    G,H,E=Sum(),Sum(),Sum()
    G.add(c0[0]**2+c0[1]**2,0,0,d*d)
    for i in I:
        a,b,h=corr(c0,coef[i])
        p,q=n[i],v[i]
        G.add(0,a*p*q-b*q*q,-2*i*(a*q*q+b*p*q),h*(p*p+q*q))
        for j in range(i,73):
            m=1 if i==j else 2
            a,b,h=corr(coef[i],coef[j])
            vi,vj=v[i],v[j]
            ri,rj=n[i]*vj,n[j]*vi
            den=ri+rj
            G.add(0,m*a*vi*vj,-m*b*(j-i)*vi*vj,h*den)
            H.add(0,2*m*a*vi*vj,0,h*den)
            a,b,h=corr(s[i],s[j])
            E.add(0,-m*b*(rj-ri),-2*m*a*(i*ri+j*rj),4*h*den)
    return G.pair(),H.pair(),E.pair()

def verify(data,b):
    (g,G),(h,H),(e,E)=moments(data)
    target=response(F(b))['beta']
    low=(g-H)/(b*G+E)/target[1]
    high=(G-h)/(b*g+e)/target[0]
    need(1-F(2,10**10)<low<high<1,('pulse fit',b,float(low),float(high)))
    return {'denominator':10**12,'relative_shortfall':interval((1-high,1-low)),
            'energy_ratio':interval((e/G,E/g)),'mode_fraction':interval((1-H/g,1-h/G))}

def direct(data):
    # Numerical scale check built into replay, independent of residues.
    # Integrate in u with midpoints on [-78,78]. Avoid t=1 in the lower trace.
    from math import exp,fsum
    terms=[(complex(x,y)/D,1j*1.5**i) for i,(x,y) in zip(range(-72,73),data)]
    def B(t):return sum(v*t/(t-z) for v,z in terms)
    base=B(-1)
    G,H,E=[],[],[]
    for i in range(-1300,1300):
        t=exp(.06*(i+.5))
        a=B(t)
        G.append(t*abs(a/(1+t))**2)
        H.append(t*(abs((a-base)/(1+t))**2+abs((B(-t)-base)/(1-t))**2))
        E.append(abs(a)**2/2)
    for xs,ref in zip((G,H,E),moments(data)):
        need(abs(.06*fsum(xs)-float(ref[0]))<1e-9,'real-line quadrature')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    pulses=json.loads((here/'pulses.json').read_bytes())
    need(list(pulses)==['0','1','100'],'rows')
    out={k:verify(p,int(k)) for k,p in pulses.items()}
    for values in pulses.values():direct(values)
    # Misassign the presets, drop quadrature, break the endpoint sum.
    for bad in (pulses['100'],[[a,0] for a,_ in pulses['1']],[[1,0]]+pulses['1'][1:]):
        try:verify(bad,1)
        except RuntimeError:continue
        raise RuntimeError('accepted altered pulse')
    if a.save:a.save.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q7 rational pulse profiles, relative deficits times 10^12',
          [row['relative_shortfall'] for row in out.values()], '3 adverse profiles')
if __name__=='__main__':main()
