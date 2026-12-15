"""Compare modular spectral moments to exact endpoint sums and polynomial composition."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
from pathlib import Path
from hashlib import sha256
import argparse, re, json

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q15B_Bands' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q15B_Bands.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q15B ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')


def band_moments(kmax,b):
    # P_{k+1}(x)=(1+x^2) P_k'(x), P_0(x)=x. Sum inverse powers
    # of shifted endpoints by cotangent differentiation.
    pol=[0,1]
    bern=[F(1)]
    for j in range(1,2*kmax+1):
        bern.append(-sum(comb(j+1,k)*bern[k] for k in range(j))/(j+1))
    ans=[]
    for r in range(1,2*kmax):
        step=[0]*(len(pol)+1)
        for j,c in enumerate(pol[1:],1):
            step[j-1]+=j*c
            step[j+1]+=j*c
        pol=step
        if r%2==0:continue
        k=(r+1)//2
        need(not any(pol[1::2]),'cotangent parity')
        value=sum(y*((2-b)/b)**i for i,y in enumerate(pol[::2]))
        top=F(value,2**(2*k)*factorial(2*k-1))
        base=(-1)**(k+1)*2**(2*k-1)*bern[2*k]/factorial(2*k)
        m=2*b**(2*k)*(top-base)/k
        need(m>0,'unphysical band integral')
        ans.append((-1)**(k-1)*m)
    need(ans[0]==b*(1-b/3),'mass')
    return ans

def composition(vals,a):
    # Expand h/(1-a h) about the constant h0, h=zS. The C code
    # instead solves the product equation one coefficient at a time.
    h0=vals[0]
    den=1-a*h0
    need(den>0,'forbidden total mass')
    n=len(vals)
    out=[h0/den]+[F(0)]*(n-1)
    power=[F(1)]+[F(0)]*(n-1)
    for k in range(1,n):
        power=[sum((vals[j]*power[i-j] for j in range(1,i-k+2)),F(0)) for i in range(n)]
        scale=a**(k-1)/den**(k+1)
        for i in range(k,n):out[i]+=scale*power[i]
    return out

def positive(vals):
    # The moment and shifted moment matrices through size 10 must be
    # strictly positive definite. The sign convention is (-1)^j.
    n=len(vals)//2
    for off in range(2):
        a=[[vals[i+j+off]*(-1)**(i+j+off) for i in range(n)] for j in range(n)]
        for j in range(n):
            v=a[j][j]
            need(v>0,(off,j,'moment pivot'))
            for i in range(j+1,n):
                factor=a[i][j]/v
                for t in range(i,n):
                    a[i][t]-=factor*a[j][t]
                    a[t][i]=a[i][t]

def compare():
    direct=[]
    for b in map(F,['1/128','1/16','1/2','1','3/2']):
        x=band_moments(20,b)
        y=composition(x,1)
        z=composition(x,-5)
        for col in (x,y,z):positive(col)
        for i,abc in enumerate(zip(x,y,z),1):
            direct.append((b.numerator,b.denominator,i,*abc))
    rows=[]
    for p in (1000003,1000033,1000037):
        need(all(p%j for j in range(2,isqrt(p)+1)),'prime')
        def mod(r):
            return (r.numerator*pow(r.denominator,-1,p))%p
        for a,b,i,x,y,z in direct:
            rows.append((p,a,b,i,mod(x),mod(y),mod(z)))
    return rows,direct

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q15B_Bands.json').read_bytes())
    serial=(args.folder/'Q15B_Bands.serial').read_bytes()
    rows,direct=compare()
    expected=['Q15B '+' '.join(map(str,row)) for row in rows]+['Q15B fail 0']
    parse(d,serial,expected)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'0'*64)]
    for line in expected:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q15B ',b'Q15B 1 ',1)))
    for x,y in changes:
        s=serial.replace(x,y,1)
        need(s!=serial,'missing changed line')
        bad=dict(d,serial=sha256(s).hexdigest(),
                 payload=[t for t in s.decode(errors='replace').splitlines() if t.startswith('Q15B ')])
        try:parse(bad,s,expected)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    for k in range(7):
        # A consistent but wrong prediction cannot pass against the actual serial.
        changed=[tuple(1-v if i==k else v for i,v in enumerate(r)) for r in rows]
        other=['Q15B '+' '.join(map(str,row)) for row in changed]+['Q15B fail 0']
        try:parse(d,serial,other)
        except RuntimeError:continue
        raise RuntimeError('missed reflected column')
    limit=(1000037-1)**2
    need(limit<2**63 and 2*limit<2**63,'signed multiplication')
    need(len(rows)==300 and len(direct)==100,'number of tests')
    different=sum(r[5]!=r[6] for r in rows)
    need(different==len(rows),'sign control')
    result=dict(rows=len(rows),residues=3*len(rows),rational_coefficients=3*len(direct),
                moment_pivots=5*3*2*10,max_modular_product=limit,
                exchanged_channel_disagreements=different,
                rejected_records=len(changes),rejected_columns=7,
                prediction_sha256=sha256(('\n'.join(expected)+'\n').encode()).hexdigest())
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15B',json.dumps(result))
if __name__=='__main__':main()
