"""Q6. Compare guest angular weights with unscaled exact Fock overlaps."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import argparse,json,re,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'checks'))
import layer as L
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()
D=10**17

def decode(payload):
    i=0
    def item(key):
        nonlocal i
        need(i<len(payload),'short data')
        m=re.fullmatch(r'Q6 '+key+r' (0|[1-9][0-9]{0,17})',payload[i])
        need(m,'format')
        i+=1
        return int(m[1])
    def cover(key,ratio,limit):
        a,b=item(key),item(key)
        need(0<a<=D*ratio<=b<=D and b-a<=limit,('range',key,a,b))
        return a,b
    n=0
    for t,w in zip(L.nodes,L.weights):
        need(item('node')==t and item('mass')==w,'table')
    for j in range(11):
        a,b=cover('norm',L.ratio(j),D//10**8)
        need(a>D*L.q0**2,'decoder contraction')
    for M in range(44,65,2):
        need(item('angles')==M,'angle count')
        lo=hi=F()
        for n0 in (1,2):
            for j in range(11):
                k=j-1+n0*M
                a,b=cover('fraction',L.fraction(j,k),D//10**7)
                n+=1
                lo+=a*L.rz(k)/(L.Z1*D)
                hi+=b*L.rz(k)/(L.Z0*D)
        hi+=L.rz(3*M-1)/(L.Z0*(1-F(8,3*M)))
        need(0<lo<=hi and hi-lo<lo/1000,'accuracy')
        if M<=48:need(lo>F(6,10**28),'early band')
        if M>=50:need(hi<F(16,10**30),'late band')
    need(item('fail')==0 and len(payload)==i,'footer')
    return n

def parse(d,serial):
    need(d['application']=='LabelScan' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'LabelScan.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q6 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'LabelScan.json').read_bytes())
    s=(a.folder/'LabelScan.serial').read_bytes()
    lean=(here.parent/'lean'/'LabelGrid.lean').read_text(encoding='utf8')
    part=lean.split('def table : List (Nat × Nat) :=',1)[1].split('def A',1)[0]
    rows=[(int(u),int(v)) for u,v in re.findall(r'\(([0-9]+),([0-9]+)\)',part)]
    need(rows==list(zip(L.nodes,L.weights)),'Lean fixture')
    checks=parse(d,s)
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q6 mass 458',b'Q6 mass 459'),
                (b'Q6 fail 0',b'Q6 fail 1'),(b'Q6 angles 44',b'Q6 angles 64'),
                (b'Q6 norm ',b'Q6 norm 9'),(b'Q6 node 1',b'Q6 node 3'),
                (b'Q6 fraction ',b'Q6 fraction 0'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q6 ')])
        try:parse(m,v)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q6 guest: 11 normalization bounds,',checks,'angular returns, 8 mutations')
if __name__=='__main__':main()
