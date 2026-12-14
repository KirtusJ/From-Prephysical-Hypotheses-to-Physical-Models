"""Q7. Check the guest bisections with an alternative interval series."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'checks'))
from retained import side
from functools import lru_cache
side=lru_cache(None)(side)
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()


def decode(payload):
    i=0
    def item(key):
        nonlocal i
        need(i<len(payload),'short data')
        m=re.fullmatch(r'Q7 '+key+r' (0|[1-9][0-9]{0,17})',payload[i])
        need(m,'format')
        i+=1
        return int(m[1])
    n=0
    for target,cap in zip([10,25,50,75,90,99],[2,2,8,32,128,1024]):
        need(item('percent')==target,'target')
        left=500*target
        right=cap*100000
        need(not side(left,target) and side(right,target),'start')
        tests=2
        bits=1
        while right-left>1:
            m=(left+right)//2
            yes=side(m,target)
            bits=2*bits+int(yes)
            if yes:right=m
            else:left=m
            tests+=1
        need(item('lower')==left and item('upper')==right and item('tests')==tests,'interval')
        need(item('bits')==bits,'comparison path')
        n+=tests
    need(item('fail')==0 and len(payload)==i and n==139,'footer')
    return n

def parse(d,serial):
    need(d['application']=='EnergyCost' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'EnergyCost.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q7 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'EnergyCost.json').read_bytes())
    s=(a.folder/'EnergyCost.serial').read_bytes()
    checks=parse(d,s)
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q7 percent 10',b'Q7 percent 11'),
                (b'Q7 fail 0',b'Q7 fail 1'),(b'Q7 upper 42060',b'Q7 upper 42061'),
                (b'Q7 lower 42059',b'Q7 lower 42060'),(b'Q7 tests 20',b'Q7 tests 19'),
                (b'Q7 bits ',b'Q7 bits 1'),(b'Q7 percent 99',b'Q7 percent 099'),(d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q7 ')])
        try:parse(m,v)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q7 guest: six bisections,',checks,'decisions recomputed, 9 mutations')
if __name__=='__main__':main()
