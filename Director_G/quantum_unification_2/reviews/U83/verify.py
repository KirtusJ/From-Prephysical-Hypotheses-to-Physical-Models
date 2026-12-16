"""Independent U83 check using weights, without the Dynkin-index tables in C.
All coordinates are thirty times traceless SU(5) weights. No network or CAS."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement as multisets
from pathlib import Path
import hashlib
import json
import re


def need(condition, name):
    if not condition:
        raise RuntimeError(name)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


ZERO=(0,)*5
Y=(-2,-2,-2,3,3)
FIVE=[tuple(30*(i==j)-6 for i in range(5)) for j in range(5)]
THREE=[tuple(30*(i==j)-10 for i in range(3)) for j in range(3)]
COLORS={1:[(0,0,0)],3:THREE,6:[add(a,b) for a,b in multisets(THREE,2)],
        8:[sub(a,b) for a in THREE for b in THREE]}
COLORS[8].remove((0,0,0))


def unit(d,n,y):
    raw=[add(c+(15*k,-15*k),tuple(y*z for z in Y))
         for c in COLORS[d] for k in range(n-1,-n,-2)]
    # One Weyl field for a real representation. Pair pseudoreal fields.
    selfdual=Counter(raw)==Counter(sub(ZERO,x) for x in raw)
    w=1 if selfdual and n%2 else 2
    weights=raw+([sub(ZERO,x) for x in raw] if w==2 else [])
    need(len(weights)==d*n*w and all(sum(a)==0 for a in weights),"weight count")
    charge=[sum(x*t for x,t in zip(a,Y,strict=True)) for a in weights]
    need(all(abs(c)==30*abs(y) for c in charge),"charge")
    nums=[sum(2*c*c for c in charge),sum(30*(x[3]-x[4])**2 for x in weights),
          sum(30*(x[0]-x[1])**2 for x in weights)]
    need(all(v%900==0 for v in nums),"index")
    # SU(5) weight-lattice test, independent of the modular formula in C.
    z=all(all((b-x[0])%30==0 for b in x) for x in weights)
    triality={1:0,3:1,6:2,8:0}[d]
    need(z==((y-4*triality-3*(n%2==0))%6==0),"central quotient")
    return (d,n,y,w),tuple(v//900 for v in nums),z,weights


def table():
    return [unit(d,n,y) for d in COLORS for n in range(1,5)
            for y in range(0 if d in (1,8) else -12,13) if (d,n,y)!=(1,1,0)]


def conjugates(lst):
    return Counter(lst+[sub(ZERO,x) for x in lst])


def references():
    ten=[add(a,b) for i,a in enumerate(FIVE) for b in FIVE[i+1:]]
    fifteen=[add(a,b) for a,b in multisets(FIVE,2)]
    adj=Counter(sub(a,b) for a in FIVE for b in FIVE)
    adj[ZERO]-=2  # Remove trace, then the omitted SM singlet.
    return {120:conjugates(FIVE),360:conjugates(ten),
            840:conjugates(fifteen),600:adj}


def classify(w,index):
    # The SM Weyl group, together with this transposition, generates S5.
    # An unequal pair disproves every SU(5) lift, even modulo singlets.
    for a in sorted(w):
        b=a[:2]+(a[3],a[2],a[4])
        if w[a]!=w[b]:
            need(a!=ZERO and b!=ZERO,"neutral")
            return False,(a,w[a],b,w[b])
    need(w==references().get(index),"unclassified symmetric character")
    return True,None


def combinations():
    states=table()
    n=len(states)
    need(n==303 and sum(z for _,_,z,_ in states)==51,"unit counts")
    delta=[(a-b,b-c) for _,(a,b,c),_,_ in states]
    by=defaultdict(list)
    for t,p in enumerate(delta):
        by[p].append(t)
    # Find all unordered multisets by the complement of the first k-1.
    sols=[]
    for k in (1,2,3):
        for p in multisets(range(n),k-1):
            q=tuple(-sum(delta[i][j] for i in p) for j in (0,1))
            for t in by[q]:
                if not p or p[-1]<=t:
                    sols.append(p+(t,))
    return states,sorted(sols,key=padded)


def padded(p):
    return p+(303,)*(3-len(p))


def enumerate_rows():
    states,sols=combinations()
    hist=[0]*3
    zh=[0]*3
    checksum=0
    complete=0
    rows=controls()+["U83 types 303 51"]
    distinctions=[]
    for p in sols:
        hist[len(p)-1]+=1
        i,j,k=padded(p)
        checksum=(1000003*checksum+(i*400+j)*400+k)%(1<<30)
        if not all(states[i][2] for i in p):
            continue
        zh[len(p)-1]+=1
        index=sum(states[i][1][0] for i in p)
        w=Counter(x for i in p for x in states[i][3])
        ok,why=classify(w,index)
        data=[states[i][0] for i in p]
        if ok:
            complete+=1
        else:
            distinctions.append((index,data,why))
        row=["U83","su5" if ok else "sol",index]+[v for fields in data for v in fields]
        rows.append(" ".join(map(str,row)))
    need((hist,zh,complete,checksum)==([0,7,190],[0,1,12],4,28659911),"census")
    rows+=["U83 count "+" ".join(map(str,hist+zh+[complete,checksum])),"U83 fail 0"]
    return rows,distinctions


GEN=[(3,2,1),(3,1,4),(3,1,-2),(1,2,3),(1,1,6)]  # 2,3 and 4 use their conjugates


def controls():
    def line(label,a):return "U83 "+label+" "+" ".join(map(str,a))
    def weyl(t):
        (_,_,_,w),m,_,_=unit(*t)
        need(all(x%w==0 for x in m),"single field")
        return tuple(x//w for x in m)
    g=list(map(sum,zip(*(weyl(t) for t in GEN))))
    h=weyl((1,2,3))
    gauginos=[0,240,360]
    gauge=[0,-11*2*60,-11*3*60]
    sm=[3*x+t//2+t0 for x,t,t0 in zip(g,h,gauge)]
    mssm=[9*x//2+3*t+t0+t1 for x,t,t0,t1 in zip(g,h,gauge,gauginos)]
    five=[2*(x+y) for x,y in zip(h,weyl((3,1,-2)))]
    need(sm==[738,-570,-1260] and mssm==[1188,180,-540] and five==[120]*3,"standards")
    weights=[]
    for k,t in enumerate(GEN):
        d,n,y=t
        raw=unit(*t)[3][:d*n]
        weights.extend(raw if k in (0,4) else [sub(ZERO,x) for x in raw])
    anomalies=[0]*6
    for a in weights:
        color=a[0]+a[1]-2*a[2]
        weak=a[3]-a[4]
        charge=sum(x*y for x,y in zip(a,Y))
        for i,v in enumerate((color**3,color**2*charge,weak**2*charge,charge**3,charge,weak**2)):
            anomalies[i]+=v
    need(anomalies[:5]==[0]*5 and anomalies[5]==4*1800,"anomalies")
    anomalies[5]//=1800
    q=unit(*GEN[0])[1]
    singlet=6**3
    return [line("cal",sm+mssm+five),line("anom",anomalies),
            line("ctl",[*q,int(len(set(q))!=1),singlet,int(singlet!=0)])]


def verify_serial(meta,serial,pins,rows):
    for key,value in pins.items():
        need(meta[key]==value,"archive field "+key)
    need(meta["qemu_reaped"] is True and meta["serial"]==hashlib.sha256(serial).hexdigest(),"cleanup")
    need(meta["payload"]==rows,"arithmetic")
    s=serial.decode("utf8").replace("\r","")
    need(pins["kernel"]+" (measured; equal" in s and s.count("starting Research (")==1 and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+pins["elf"]+r"\)",s),"execution inputs")
    need(s.count("Research ended ")==1 and "ended FAULT" not in s and "KERNEL STOPPED:" not in s
         and "\n"+"\n".join(rows)+"\nResearch ended DONE: exit 0 after " in s,"guest rows")
    frames=re.search(r"Research ended DONE:.*?(\d+) frames given back, (\d+) free before and (\d+) after",s)
    need(frames and int(frames[1])>0 and frames[2]==frames[3],"frames")
    need([x for x in s.splitlines() if x.startswith(pins["application"].split("_")[0]+" ")]==rows,"extra row")


def archive(folder,pins,rows,serial_digest):
    app=pins["application"]
    source=folder/(app+".c")
    need(hashlib.sha256(source.read_bytes()).hexdigest()==pins["source"],"C source")
    for p in (folder/"run.py",folder.parent.parent/"guest"/"run.py"):
        if p.exists():
            need(hashlib.sha256(p.read_bytes()).hexdigest()==pins["loader"],"loader")
            break
    else: raise RuntimeError("missing loader")
    base=folder/"logs"/app
    meta=json.loads(base.with_suffix(".json").read_bytes())
    serial=base.with_suffix(".serial").read_bytes()
    verify_serial(meta,serial,pins,rows)
    need(meta["serial"]==serial_digest,"serial identity")
    count=0
    for i,row in enumerate(rows[:-1]):
        terms=row.split()
        for j in range(2,len(terms)):
            changed=terms.copy()
            changed[j]=str(int(changed[j])+1)
            text=" ".join(changed)
            b=serial.replace(row.encode(),text.encode(),1)
            v={**meta,"payload":rows.copy(),"serial":hashlib.sha256(b).hexdigest()}
            v["payload"][i]=text
            try:verify_serial(v,b,pins,rows)
            except RuntimeError as err:
                need(str(err)=="arithmetic","incorrect control")
                count+=1
            else:raise RuntimeError("accepted arithmetic mutation")
    for changes in ({"qemu_reaped":False},{"elf":"a"*64}):
        try:verify_serial({**meta,**changes},serial,pins,rows)
        except RuntimeError:count+=1
        else:raise RuntimeError("accepted guest mutation")
    print(app,len(rows),"rows matched,",count,"adverse edits rejected.")


PINS={
    "source": "c3e19c6008693f0b1829899947363065ae7d341c8e4f6504fa75ac0222da2197",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "elf": "f87c51b408aad28ed424dfe75c3506b0480919d24732a3405d06286ecbd1a3b8",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "application": "U83_Indices"
}
SERIAL="a72f54a00b662d1edea85fff1c82f7810535e232014f333bdbb359a25d43c3f6"


if __name__=="__main__":
    results,witnesses=enumerate_rows()
    archive(Path(__file__).resolve().parent,PINS,results,SERIAL)
    print("197 equal shifts, 13 quotient spectra, four complete up to singlets. Nine failed transpositions.")
    for z in witnesses:print(*z)
