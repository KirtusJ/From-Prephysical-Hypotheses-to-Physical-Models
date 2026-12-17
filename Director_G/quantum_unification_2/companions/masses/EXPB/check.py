import re,sys,json,hashlib
from pathlib import Path
from flint import arb as R, fmpq as Q, ctx
BASE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(x,reason):
    if not x:raise ArithmeticError(reason)
def certify(d):
    out=BASE/d
    facts=json.loads((out/'bounds.json').read_text('utf8'))
    check(facts["application"]=="EXPB" and facts["qemu_reaped"] is True,"status")
    for key,name in (("source","guest.c"),("solver","bounds.c"),("cases","cases.h"),("loader","launch.py")):
        check(digest(BASE/name)==facts[key],"bad input")
    sig=(out/'bounds.serial').read_bytes()
    check(hashlib.sha256(sig).hexdigest()==facts['serial'],"bad serial")
    lines=sig.decode('utf8').splitlines()
    check(any(facts["kernel"]+" (measured; equal" in s for s in lines),"kernel")
    check(any("starting Research (" in s and facts["elf"] in s for s in lines),"elf")
    check(len([s for s in lines if s.startswith("Research ended DONE: exit 0 after ")])==1,"failed exit")
    cases=[tuple(map(int,x)) for x in re.findall(r'{(\d+)ULL,(\d+)ULL,(\d+)}',(BASE/'cases.h').read_text())]
    payload=[s for s in lines if s.startswith("EXPB ")]
    check(payload==facts["payload"] and payload[-1]=="EXPB fail 0","data")
    check(len(payload)==len(cases)+2,"count")
    ctx.prec=160
    D=1<<57
    label,n,lo,hi=payload[0].split()
    check(n=='0' and int(lo)<D*R.pi()<int(hi),"pi")
    widths=[]
    for i,(row,(p0,q0,v0)) in enumerate(zip(payload[1:-1],cases,strict=True),1):
        j,p,q,v,a,b,s=map(int,row.split()[1:])
        check((i,p0,q0,v0)==(j,p,q,v),"test")
        if v0:
            check(v==1 and (q==0 or q>2**31 or p>9*q) and a==b==s==0,"adverse")
            continue
        lower,upper=Q(a*2**s,D),Q(b*2**s,D)
        y=(2*R.pi()*Q(p,q)).exp()
        check(0<lower<=y<=upper and (upper-lower)*10**11<lower,"enclosure")
        widths.append(float((upper-lower)/lower))
        if i<=6:print(i,Q(p,q),int(lower*1000),int(upper*1000)+1,"milli")
    print(len(widths),"bounded exponents, maximum relative width",max(widths),len(cases)-len(widths),"invalid rejected")
if __name__=="__main__":certify(sys.argv[1])
