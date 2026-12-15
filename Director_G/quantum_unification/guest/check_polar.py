"""Exact two-axis polarization calculation. One entry is a 16-coefficient
integer in Z[z]/(z^16+1), z=exp(i*pi/16). No numerical trigonometry.
"""
from math import comb,isqrt
from fractions import Fraction
from itertools import product
from collections import defaultdict
from hashlib import sha256
import argparse,json,re
from pathlib import Path
M=8
D=223
SCALE=16*(2*D)**(4*M) # multiply the normalized witness by this
N=32
PREC=170
FP=1<<PREC
ONE=(1,0)
ZERO=(0,0)
I=(ONE,ZERO,ZERO,ONE)
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1])
def mult(a,b):
    return tuple(add(mul(a[2*i],b[j]),mul(a[2*i+1],b[2+j]))
                 for i,j in product(range(2),repeat=2))
def rot(a,b,s=1):
    return ((218,21*a*s),(21*b*s,0),(-21*b*s,0),(218,-21*a*s))

def single(U):
    # p,q count minus helicities on bra and ket. c is their overlap count.
    pw=[]
    for value in U:
        line=[ONE]
        for _ in range(M):line.append(mul(line[-1],value))
        pw.append(line)
    out=defaultdict(lambda:ZERO)
    for p,q in product(range(M+1),repeat=2):
        for c in range(max(0,p+q-M),min(p,q)+1):
            a=(comb(M,p)*comb(p,c)*comb(M-p,q-c),0)
            for i,r in enumerate((M-p-q+c,q-c,p-c,c)):
                a=mul(a,pw[i][r])
            out[p,q]=add(out[p,q],a)
    return [(p,q,x) for (p,q),x in out.items() if x!=ZERO]

def join(U,V):
    k=defaultdict(lambda:ZERO)
    a=single(U);b=single(V)
    for i,j,x in a:
        for p,q,y in b:k[i+p,j+q]=add(k[i+p,j+q],mul(x,y))
    return [(p,q,x) for (p,q),x in k.items() if x!=ZERO]

def polynomial():
    # All terms have 32 elementary factors of 1/D, including
    # second powers on a single frequency with I on the other.
    coeff=defaultdict(int)
    def include(l,r,a,x):
        if a%32<16:coeff[l%32,r%32,a%16]+=x
        else:coeff[l%32,r%32,a%16]-=x
    def term(A,B,weight,imag=False):
        K=join(A,B)
        for p,q,x in K:
            for a,b,y in K:
                h=2*((M-q)*(M-b)-(M-p)*(M-a))
                X,Y=mul(x,y)
                if imag:
                    # 2 Im z = -i z + conjugate(-i z).
                    include(a-b,p-q,h-8,X)
                    include(a-b,p-q,h,Y)
                    include(b-a,q-p,8-h,X)
                    include(b-a,q-p,-h,Y)
                else:
                    include(a-b,p-q,h,weight*X)
                    include(a-b,p-q,h+8,weight*Y)
    include(0,0,0,-4*(2*D)**(4*M))
    for s in [1,-1]:
        U=rot(2,-1,s);V=rot(-1,-2,s)
        for T in [U,V]:
            term(mult(T,T),I,-1)
            need(mult(T,rot(2,-1,-s) if T==U else rot(-1,-2,-s))==
                 tuple((v[0]*D**2,0) for v in I),'unitarity')
        for u in [1,-1]:
            W=rot(-1,-2,u)
            term(U,W,2)
            term(mult(U,W),I,1,True)
    return [(l,r,a,x) for (l,r,a),x in coeff.items() if x]

def grid(coeff):
    out={}
    for l in range(N):
        v=defaultdict(int)
        for a,b,j,x in coeff:
            j+=l*a
            v[b,j%16]+= x if j%32<16 else -x
        for r in range(N):
            z=[0]*16
            for (b,j),x in v.items():
                i=(j+b*r)%32
                z[i%16]+= x if i<16 else -x
            need(z[8]==0 and all(z[i]==-z[16-i] for i in range(1,8)),'nonreal')
            out[l,r]=tuple(z)
    for (l,r),z in out.items():
        need(z==out[r,l]==out[-l%32,-r%32],'reflection')
    return out

def precision():
    # 2 cos(pi/16) by three positive half-angle square roots.
    lo=hi=0
    for _ in range(3):
        lo=isqrt((2*FP+lo)*FP)
        hi=isqrt((2*FP+hi)*FP)+1
    r=[(2*FP,2*FP),(lo,hi)]
    for i in range(2,8):
        x,y=r[-1];a,b=r[-2]
        need(x>0,'angle')
        r.append((lo*x//FP-b,(hi*y+FP-1)//FP-a))
    return [(FP,FP)]+r[1:]
PRECISION=precision()
def enclosure(z):
    lo=hi=0
    for c,(a,b) in zip(z,PRECISION):
        lo+=min(c*a,c*b);hi+=max(c*a,c*b)
    return Fraction(lo,SCALE*FP),Fraction(hi,SCALE*FP)
def distance(x):return min(x,32-x)
def law(out):
    v=out[0,0]
    base=enclosure(v)
    loss=[]
    for (x,y),z in out.items():
        n=max(distance(x),distance(y))
        if n==0 or (x-y)%2:continue
        a,b=enclosure([u-w for u,w in zip(v,z)])
        loss.append((a/(2*n),b/(2*n),x,y))
    a,b,x,y=max(loss)
    w=out[x,y];n=max(distance(x),distance(y))
    ties=[(u,v) for _,_,u,v in loss if out[u,v]==w and max(distance(u),distance(v))==n]
    other=max(e for _,e,u,v in loss if (u,v) not in ties)
    need(other<a<=b and 0<base[0]<2*n*a,'slope and first zero')
    root=(base[0]/b,base[1]/a)
    return base,(a,b),root,ties,n

here=Path(__file__).resolve().parent
def digest(f):return sha256(f.read_bytes()).hexdigest()

def folds(G):
    rows=[]
    p=65537
    for j in range(1,32,2):
        w=pow(2,j,p)
        need(pow(w,16,p)==p-1,'primitive root')
        acc=0
        for l,r in product(range(32),repeat=2):
            x=sum(v*pow(w,i,p) for i,v in enumerate(G[l,r]))%p
            acc=(1000003*acc+x)%(1<<64)
        rows.append((f'root{j:02}',acc))
    for par,key in [(1,'odd'),(0,'even')]:
        cost=sum(2*max(distance(l),distance(r)) for l,r in G if l%2==r%2==par)
        rows.append((key,cost))
        need(3*M*cost==4*M*M*(8*M*M-2+3*(1-par)),'survival sum')
    return rows+[('norm',pow(446,32,p)),('fail',0)]

def decode(payload,ref):
    need(payload==ref,"schedule ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q12_Polar' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q12_Polar.c'),'source')
    need(d['loader']==digest(here/'run.py'),'runner')
    need(d['serial']==sha256(serial).hexdigest(),'serial hash')
    s=serial.decode(errors='replace')
    need('UEFI v' in s and 'display: Bochs, 1920x1080' in s,'configuration')
    need(d['kernel']=='52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550' and
         d['kernel']+' (measured; equal' in s,'kernel')
    need(re.fullmatch('[a-f0-9]{64}',d['elf']) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+d['elf']+r"\)",s),'program')
    need(s.count('Research ended')==1 and re.search(r'Research ended DONE: exit 0 ',s) and
         'ended FAULT' not in s and 'KERNEL STOPPED:' not in s,'status')
    rows=[t for t in s.splitlines() if t.startswith('Q12 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)


def decimals(iv):
    a,b=iv
    need(0<=b-a<Fraction(1,10**43),'enclosure width')
    d=10**15
    return [int((a*d)//1),int(-((-b*d)//1))]

def flag_attack():
    # If only the binary choice of procedure is disclosed, use a different
    # product state at each procedure. For procedure two each spin has
    # Bloch coordinates (27,-24,8)/37. A trace of a product rotation
    # against one spin, raised to 16, gives its collective expectation.
    var=(1+(2*Fraction(218,223)**2-1)**16)/2-Fraction(218,223)**32
    need(27**2+24**2+8**2==37**2,'Bloch norm')
    state=((45,0),(27,24),(27,-24),(29,0))
    im=0
    for s,t in product([-1,1],repeat=2):
        z=mult(state,mult(rot(2,-1,s),rot(-1,-2,t)))
        a=add(z[0],z[3])
        for _ in range(4):a=mul(a,a)
        im+=a[1]
    im=Fraction(im,4*(74*D**2)**16)
    fake=(im-var)/2
    need(fake>Fraction(8,100),'flag attack')
    return dict(pair_variance=decimals((var,var)),single_imag=decimals((im,im)),forged=decimals((fake,fake)))

def cert(G):
    vac,loss,zero,ties,n=law(G)
    need(ties==[(8,8),(24,24)] and n==8,'extreme class')
    need(vac[0]>Fraction(20674,10**6) and loss[1]<Fraction(19997,10**6),'witness')
    need(zero[0]>Fraction(1033917,10**6) and zero[1]<Fraction(1033918,10**6),'threshold')
    table=sha256(json.dumps([[x,y,G[x,y]] for x,y in sorted(G)],separators=(',',':')).encode()).hexdigest()
    return {'meaning':'Each pair is an outward integer enclosure at the denominator below.',
            'denominator':10**15, 'coefficient_table_sha256':table,
            'scale':SCALE,'vacuum_numerator':G[0,0],'bad_numerator':G[8,8],
            'setting_attack':flag_attack(),'vacuum_score':decimals(vac),'loss_per_k':decimals(loss),
            'first_miss_in_units_of_k':decimals(zero),'sharp_cost_classes':ties,
            'scores':[[l,r,decimals(enclosure(G[l,r]))] for l,r in sorted(G) if (l-r)%2==0]}
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    G=grid(polynomial())
    comp=cert(G)
    d=json.loads((a.folder/'Q12_Polar.json').read_bytes())
    s=(a.folder/'Q12_Polar.serial').read_bytes()
    ref=[f'Q12 {k} {v}' for k,v in folds(G)]
    need(len(ref)==20 and parse(d,s,ref)==20,'total')
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for row in ref:changes.append((row.encode(),(row+'1').encode()))
    for x,y in changes:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        sub=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q12 ')])
        try:parse(sub,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    if a.save:a.save.write_bytes((json.dumps(comp,separators=(',',':'))+'\n').encode())
    print('PASS Q12 guest and exact host coefficients, 512 allowed charges,',len(changes),'mutations')
if __name__=='__main__':main()
