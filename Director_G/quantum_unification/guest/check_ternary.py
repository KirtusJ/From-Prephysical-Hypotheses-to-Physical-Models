"""Paper 05 finite reading optimization, independent host reconstruction from
the frame tree and signed pair differences. Includes exact repair and guard
calculations. Python standard library. Assumes checks/tree.py is present."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from math import comb
from itertools import combinations_with_replacement,product,permutations
import re,sys,json,runpy
here=Path(__file__).resolve().parent
def need(p,s):
    if not p:raise RuntimeError(s)
def digest(f):return sha256(f.read_bytes()).hexdigest()
def cols(k):
    return [v for v in product((0,1,-1),repeat=4) if sum(abs(j) for j in v)==k and next(x for x in v if x)==1]
def support(w,v):return 2*abs(sum(x*y for x,y in zip(w,v)))
def tree():
    t=runpy.run_path(str(here.parent/'checks'/'tree.py'))
    _,E=t['graph'](6)
    ans=[];data={}
    for h in range(7):
        n=1<<h
        A={}
        rays=0
        for (l,b) in E:
            if l>h:continue
            rays+=1
            x,y,r,s,u,v=b
            # projector differences on the four pairs of sender states
            c=u*u+v*v
            w=tuple(i<<(h-l) for i in (2*(x*r+y*s),2*(x*s-y*r),x*x+y*y-c,r*r+s*s-c))
            A[w]=(l,b)
        row=[h,rays*4]
        witnesses=[]
        for k in (2,3):
            z=0
            for v in cols(k):
                w=max(A,key=lambda w:support(w,v))
                c=support(w,v)
                e=sum(i*j for i,j in zip(w,v))
                witnesses.append((v,A[w],1 if e>=0 else -1,c))
                z+=c
            row.append(2*z)
        pair=Q(row[2],2*n*48);triple=Q(row[3],2*n*96)
        score=(3*pair+triple)/4
        need((score>Q(2,3))==(h>=4),'threshold for these states')
        # Alternative law collapses onto the first level for this signed score.
        if h<=1:alt=(pair,triple)
        row.extend([int(alt[0]*2*n*48),int(alt[1]*2*n*96)])
        tags=['level','vectors','wave_pair','wave_triple','alt_pair','alt_triple']
        ans.extend('Q1 '+a+' '+str(b) for a,b in zip(tags,row))
        data[h]=dict(denom=n,beta=[str(pair),str(triple)],score=str(score),witness=witnesses)
        print(h,rays,pair,triple,score)
    need(pair==Q(145,192) and triple==Q(153,256),'level 6')
    need((pair*Q(31,32))**2>Q(1,2) and (triple*Q(31,32))**2>Q(1,3),'target magnitude')
    need((Q(223,384)-Q(1,80))**2<Q(1,3),'level 5 fails corner')
    return ans+['Q1 fail 0'],data
def rival():
    # Different preparation pairs, same max over projective tests.
    t=runpy.run_path(str(here.parent/'checks'/'tree.py'))
    _,E=t['graph'](3)
    h=[t['canon'](0,tuple(int(i==2*j) for i in range(6))) for j in range(3)]
    pairs=[(h[0],h[1]),(h[0],h[2]),(h[1],h[2]),
           (t['canon'](1,(0,0,1,0,1,0)),t['canon'](1,(0,0,1,0,-1,0)))]
    features=[[t['ip'](a,z)-t['ip'](b,z) for a,b in pairs] for z in E]
    a,b=[sum(max(support(w,v) for w in features) for v in cols(k)) for k in (2,3)]
    need((a,b)==(Q(69,2),Q(105,2)) and (6*a+b)/384==Q(173,256),'alternate encoder')
    print('changed preparation pairs, 3 layers',a,b,(6*a+b)/384)
def partition(m,p,T):
    a=p/m;b=(1-p)/(8-m)
    return sum(comb(m,j)*comb(8-m,n-j)*abs(j*a-(n-j)*b)/comb(8,n)
               for n in T for j in range(n+1))
def repair():
    R=Q(139,329);X=(1,3,4);Y=(2,3,3)
    low=[];up=[]
    for m in range(1,5):
        points={Q((n-j)*m,(n-j)*m+j*(8-m)) for n in X+Y for j in range(n+1)}
        v,p=min(((20*partition(m,p,X)+27*partition(m,p,Y))/47,p) for p in points)
        low.append((m,str(p),str(v)))
        need(v>=R,'repair lower')
    for T in combinations_with_replacement(range(1,7),3):
        if sum(T)!=8:continue
        u=(22*partition(3,Q(6,11),T)+25*partition(4,Q(1,2),T))/47
        need(u<=R,'repair upper')
        up.append((T,str(u)))
    # reserve 8 equal mass correction events with dyadic weights
    t=Q(1,2**15)
    need((Q(1319,100000)+8*t)/(1-8*t) > R/32,'deliberate overclaim')
    # smaller guarded cube 1/80, including rounding target to 12 binary places
    need((Q(1,80)+Q(1,8192)+8*t)/(1-8*t)<R/32,'rounding interior')
    need(Q(225,2**23)<t,'caratheodory guard')
    print('repair',low,up,'cube',R/32)
    return {'low':low,'up':up,'radius':str(R)}
def parse(d,serial,oracle):
    need(d['application']=='Ternary' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Ternary.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q1 ')]
    need(rows==d['payload']==oracle,'wrong payload or order')
def main():
    oracle,data=tree()
    rival()
    cert=repair()
    folder=Path(sys.argv[sys.argv.index('--logs')+1]) if '--logs' in sys.argv else here/'logs'
    d=json.loads((folder/'Ternary.json').read_bytes())
    s=(folder/'Ternary.serial').read_bytes()
    parse(d,s,oracle)
    for a,b in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q1 level 6',b'Q1 level 5'),
                (b'Q1 fail 0',b'Q1 fail 1'),(b'Q1 alt_pair 4352',b'Q1 alt_pair 4640'),
                (b'Q1 wave_triple 7344',b'Q1 wave_triple 7343'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(a,b);need(v!=s,'mutation')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q1 ')])
        try:parse(m,v,oracle)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    if '--save' in sys.argv:
        Path(sys.argv[sys.argv.index('--save')+1]).write_text(
            json.dumps(dict(records=data,repair=cert),separators=(',',':'))+'\n',encoding='utf8')
    print('PASS all 7 levels, partition guards, status and 6 adverse cases')
if __name__=='__main__':main()
