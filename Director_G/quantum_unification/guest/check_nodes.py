"""Q8.B. Compare the modular differential ranks with rational ranks.
Build columns by symbolic differentiation of the real coordinate map.
"""
from itertools import product
from sympy import symbols, Matrix, I, expand, ZZ
from sympy.polys.matrices import DomainMatrix
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()


def data(blend):
    a,b,c,d,t=symbols('a b c d t',real=True)
    w,z=a+I*b,c+I*d
    F=[t]
    for h in [w,w**2,w**3-blend*z**2,z,w*z,z**3]:
        F.extend(expand(t*h).as_real_imag())
    J=Matrix(F).jacobian([t,a,b,c,d]).subs(t,1)
    for vals in product([-1,0,1],repeat=4):
        rows=J.subs(dict(zip((d,c,b,a),vals))).tolist()
        need(all(x.is_Integer for row in rows for x in row),'integer Jacobian')
        yield DomainMatrix.from_list([list(map(int,row)) for row in rows],ZZ)
def trials():
    for blend in (0,1):
        columns=list(data(blend))
        rows=[M.hstack(N).rank() for i,M in enumerate(columns) for N in columns[:i]]
        counts=Counter(rows)
        need(len(rows)==3240 and (counts=={10:3240} if blend else counts=={8:36,9:288,10:2916}),'ranks')
        code=0
        for n in rows:
            code=(code*257+n)%1000000007
        yield 'blend',blend
        yield 'common',9*36
        for j in range(11):
            yield 'histogram',counts[j]
        yield 'full',counts[10]
        yield 'ordered',code
    yield 'fail',0

def decode(payload,ref):
    need(payload==ref,"pair ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='Q8B_Nodes' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q8B_Nodes.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q8B ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'Q8B_Nodes.json').read_bytes())
    s=(a.folder/'Q8B_Nodes.serial').read_bytes()
    ref=[f'Q8B {k} {v}' for k,v in trials()]
    need(len(ref)==31 and parse(d,s,ref)==31,'total')
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q8B common 324',b'Q8B common 325'),
                (b'Q8B fail 0',b'Q8B fail 1'),(b'Q8B ordered 112719686',b'Q8B ordered 112719687'),
                (b'Q8B full 3240',b'Q8B full 3239'),(b'Q8B histogram 288',b'Q8B histogram 289'),
                (d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q8B ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q8B guest: 6480 rank tests, 7 mutations')
if __name__=='__main__':main()
