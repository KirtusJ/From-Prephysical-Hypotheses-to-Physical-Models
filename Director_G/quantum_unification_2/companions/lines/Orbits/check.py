import re,sys,json,hashlib
from pathlib import Path
BASE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(x,reason):
    if not x:raise ArithmeticError(reason)
def payload(d):
    out=BASE/d
    facts=json.loads((out/'bounds.json').read_text('utf8'))
    check(facts["application"]=="ORBITS" and facts["qemu_reaped"] is True,"status")
    for key,name in (("source","guest.c"),("solver","bounds.c"),("cases","cases.h"),("loader","launch.py")):
        check(digest(BASE/name)==facts[key],"bad input")
    sig=(out/'bounds.serial').read_bytes()
    check(hashlib.sha256(sig).hexdigest()==facts['serial'],"bad serial")
    lines=sig.decode('utf8').splitlines()
    check(any(facts["kernel"]+" (measured; equal" in s for s in lines),"kernel")
    check(any("starting Research (" in s and facts["elf"] in s for s in lines),"elf")
    check(len([s for s in lines if s.startswith("Research ended DONE: exit 0 after ")])==1,"failed exit")
    check(not any("ended FAULT" in s or "KERNEL STOPPED:" in s for s in lines),"fault")
    check(facts["kernel"]=="52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550","pinned kernel")
    check(facts["disk"]=="3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65","pinned image")
    data=[s for s in lines if s.startswith("ORBITS ")]
    check(data==facts["payload"] and data[-1]=="ORBITS fail 0","payload")
    return [list(map(int,s.split()[1:])) for s in data[:-1]]

from math import gcd


def expected():
    for n in range(2,49):
        ds=[p for p in range(1,n+1) if n%p==0]
        torsion=[p for p in ds if n%(p*p)==0]
        yield [n,sum(ds),sum(gcd(p,n//p) for p in ds),len(torsion)]
        for p in ds:
            for b in range(p):
                g=gcd(b,p)
                yield [n,p,b,p//g,gcd(n//p,p),g,gcd(n//p,p,b)]


def test(rows):
    N=i=j=k=0
    for row,ref in zip(rows,expected(),strict=True):
        check(row==ref,"line orbit formula")
        if len(row)==4:
            if row[0] in (4,6,12,48):print("finite",row)
            N+=1
        else:
            if row[:3] in ([4,2,1],[4,2,0],[8,4,2],[24,4,2],[36,6,4]):
                print("lift",row)
            i+=1
            j+=row[-1]>1
            k+=row[4]>1 and row[-1]==1
    print(N,"moduli,",i,"lifts,",j,"with several orbits,",k,"fully merged by the extra shear")


if __name__=="__main__":
    test(payload(sys.argv[1] if len(sys.argv)>1 else 'Run1'))
