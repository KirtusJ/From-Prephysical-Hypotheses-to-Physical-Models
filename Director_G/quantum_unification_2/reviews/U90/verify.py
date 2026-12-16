"""U90. Guest audit uses U89 results as inputs. Independently reconstruct
integer readouts, then test the arithmetic and the signs as separate claims."""
from pathlib import Path
import json,re,hashlib,runpy,math
from fractions import Fraction as F
HERE=Path(__file__).resolve().parent
src=HERE.parent/'U89'
host=runpy.run_path(str(src/'host.py'))
need,SM,W,parts,top=map(host.get,['need','SM','W','PARTS','C'])
P=10_000_000
a0=[590200000,295850000,84750000]
R=range(3)
def ticks(x):
    a=F(x)*P
    need(a.denominator==1,'printed precision')
    return int(a)
def vector(s):return list(map(ticks,s.split(',')))

def seeds():
    sv=[s.split() for s in dict.fromkeys((src/'evidence.txt').read_text(encoding='utf8').splitlines())]
    for r in sv:
        if len(r)>12 and r[0] in ('11','12') and r[1]=='3600' and r[6]=='G,a' and r[3]=='narrow':
            yield int(r[0]),r[5],F(r[2]),vector(r[7]),ticks(r[4].split(',')[1][:-1]),ticks(r[9]),vector(r[12])
    for r in sv:
        if len(r)==6 and (r[0],r[2]) in {('10','201'),('11','120')}:
            yield int(r[0]),r[2],F(r[1]),vector(r[3]),ticks(r[4]),0,[]

def nearest(n,d):
    return (-1 if n<0 else 1)*((abs(n)+d//2)//d)
def Q(xs):return [int(x) if F(x).denominator==1 else fail() for x in xs]
def fail():raise ValueError("not integral")
def flat(xs):return [v for row in xs for v in row]
def line(tag,*seq):return 'U90 '+tag+' '+' '.join(str(t) for t in seq)
def rows():
    trials=list(seeds())
    need(len(trials)==12,'fixtures')
    mis=dis=0
    high=[]
    raw=[]
    for r,(idx,order,y,d,L,g,da) in enumerate(trials):
        units=[parts[idx][int(k)] for k in order]
        seg=[Q(30*t for t in SM[:3])]
        step=[Q(30*t for t in u[:3]) for u in units]
        B=[Q(150*t for t in u[3:]) for u in units]
        for u in step:seg.append([x+z for x,z in zip(seg[-1],u,strict=True)])
        need(sum((seg[-1][i]-seg[0][i])*W[i] for i in R)==0,'null')
        yield line("seg",r,idx,*flat(seg),sum(abs(x[2])<=10 for x in seg))
        def action(bins):
            return [sum(seg[j][i]*h for j,h in enumerate(bins)) for i in R]
        def node(k):
            return [x-nearest(113*v,21300) for x,v in zip(a0,action(d[:k]),strict=True)]
        nodes=[node(k) for k in range(5)]
        mn=min(flat(nodes))
        yield line("nod",r,*flat(nodes[1:]),mn,int(mn>=5*P))
        l=d[1]+d[2]
        yield line("len",r,l,l-L,46051702-l)
        yield line("sen",r,*(sum(nearest(B[k][3*i+j]*P,nodes[k+1][j]) for j in R for k in R) for i in R))
        if g:
            q=[]
            for i in R:
                e=nodes[4][i]+da[i]-g
                b=e-nearest(seg[0][i]*100000*113,21300)
                mis+=int(abs(e)>30)
                dis+=int(abs(b)<=30)
                q.extend((e,b))
            yield line("res",r,*q)
            weights=Q(150*SM[j+3]+sum(bb[j] for bb in B) for j in range(9))
            c=[]
            for floor in [0,15,30,60]:
                p=[]
                for i in R:
                    n=abs(sum(weights[3*i:3*i+3]))
                    m=max(abs(seg[-1][i]),floor)
                    p.append(nearest(1000*nearest(n*113*10**9,71*m),g) if m else -1)
                c.extend(p+[sum(2997000<=x<=3003000 for x in p),sum(x>3003000 for x in p)])
            yield line("rho",r,*c)
            # Isolate rounding pi from the guest's test. Values remain
            # the printed inputs throughout, not refitted states.
            residual=[a0[i]-v/(60*math.pi)+da[i]-g for i,v in enumerate(action(d))]
            high.extend(residual)
            rho=abs(sum(weights[-3:])*P/(150*g)-float(top[2]*y)/(4*math.pi))/(4*math.pi*13)
            raw.append((r,round(max(map(abs,residual))/P,10),round(rho,8)))
        offsets=[sum(d[:j]) for j in range(5)]
        for j,z in enumerate([-6931472,0,6931472]):
            ts=[0]+[max(0,min(offsets[-1],v+z)) for v in offsets[1:4]]+[offsets[-1]]
            adjust=[ts[k+1]-offsets[k+1] for k in R]
            delta=[x-y for x,y in zip(action([b-a for a,b in zip(ts,ts[1:])]),action(d),strict=True)]
            need(all(x+sum(a*u[i] for a,u in zip(adjust,step))==0 and bool(x)==bool(z) for i,x in enumerate(delta)),'payback')
            yield line("xi",r,j,sum(t!=z for t in adjust),*delta)
    need((mis,dis)==(6,0),'failed prediction is part of the record')
    need(max(map(abs,high))<30,'full pi does not remove the discrepancies')
    print('U90 full pi diagnostic: index, maximum absolute residual, inferred full-color ratio at G')
    for k in raw:print(*k)
    yield line("chk",0,mis,dis,0)
    yield line("fail",0)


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
            except ValueError as err:
                need(str(err)=="arithmetic","incorrect control")
                count+=1
            else:raise RuntimeError("accepted arithmetic mutation")
    for changes in ({"qemu_reaped":False},{"elf":"a"*64}):
        try:verify_serial({**meta,**changes},serial,pins,rows)
        except ValueError:count+=1
        else:raise RuntimeError("accepted guest mutation")
    print(app,len(rows),"rows matched,",count,"adverse edits rejected.")

PINS={
    "source": "043a3858fb49656be09905e1662daaab80c91013194564edef3302991641c143",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "elf": "b81b1a9f69c87aa184cd0f8ad6054ffa263d9bb3a11f918df5370b921d906ca6",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "application": "U90_Guards"
}
SERIAL="f041a0e6d50a31a7095913f9070abf8c06cb9cb9b9a98c89e273104ec0abd3bf"

if __name__=='__main__':archive(HERE,PINS,list(rows()),SERIAL)
