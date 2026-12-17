import re,sys,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
BASE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(x,reason):
    if not x:raise ArithmeticError(reason)
def certify(d):
    out=BASE/d
    facts=json.loads((out/'bounds.json').read_text('utf8'))
    check(facts["application"]=="POWB" and facts["qemu_reaped"] is True,"status")
    for key,name in (("source","guest.c"),("solver","bounds.c"),("cases","cases.h"),("loader","launch.py")):
        check(digest(BASE/name)==facts[key],"bad input")
    sig=(out/'bounds.serial').read_bytes()
    check(hashlib.sha256(sig).hexdigest()==facts['serial'],"bad serial")
    lines=sig.decode('utf8').splitlines()
    check(any(facts["kernel"]+" (measured; equal" in s for s in lines),"kernel")
    check(any("starting Research (" in s and facts["elf"] in s for s in lines),"elf")
    check(len([s for s in lines if s.startswith("Research ended DONE: exit 0 after ")])==1,"failed exit")
    import runpy
    caseset=runpy.run_path(str(BASE/'suite.py'))
    check((BASE/'cases.h').read_text()==caseset['header'](),"cases")
    cases=list(caseset['suite']())
    payload=[s for s in lines if s.startswith("POWB ")]
    check(payload==facts["payload"] and payload[-1]=="POWB fail 0","data")
    check(len(payload)==len(cases)+1,"count")
    bounds=[]
    for i,(row,case) in enumerate(zip(payload[:-1],cases,strict=True),1):
        j,p,q,k,r,v,a,b=map(int,row.split()[1:])
        check((i,*case)==(j,p,q,k,r,v),"test")
        if v:
            check(a==b==0 and v in (1,2),"invalid return")
            continue
        L,H=Q(a,10**12),Q(b,10**12)
        check(0<=L<=H<=4 and b-a in [0,1],"bounds")
        y=Q(p,q)**k
        check((L**r<y<H**r) if b>a else L**r==y,"enclosure")
        if i<=4:print(i,p,q,k,r,a,b)
        bounds.append((L,H))
    print(len(bounds),"powers",len(cases)-len(bounds),"adverse refusals")
    def show(l,h):
        return (int(l*10**10),int(h*10**10)+1)
    for i in range(14):
        (l,h),(a,b)=bounds[2*i:2*i+2]
        print(i,'7/4,1.001',*show(l*a*Q(7007,4000),h*b*Q(7007,4000)),
              '11/5',*show(l*a*Q(11011,5000),h*b*Q(11011,5000)),
              'central',*show(l*a*Q(283900,172856),h*b*Q(283900,172856)))
if __name__=="__main__":certify(sys.argv[1])
