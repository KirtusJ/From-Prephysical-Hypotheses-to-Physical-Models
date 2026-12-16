"""U89. Reconstruct every fraction emitted by the measured guest."""
import hashlib, re, json, runpy
from pathlib import Path
from fractions import Fraction as F
HERE=Path(__file__).resolve().parent
host=runpy.run_path(str(HERE/'host.py'))
need,SM,W,V=map(host.get,['need','SM','W','independent'])
CAT=[[1,2,3],[3,1,-2],[3,1,4],[3,2,1],[1,1,6],[1,3,0],[1,3,6],[8,1,0],[3,2,-5],[3,3,-2],[6,1,2],[8,2,3],[3,1,-8],[1,1,12],[6,2,5],[6,1,-4],[8,1,6],[8,3,0],[3,3,4],[6,1,8],[6,2,-1],[6,1,-10],[6,3,-4],[6,2,-7]]

def line(name,*nums):
    return "U89 "+name+" "+" ".join(map(str,nums))

def frac(name,ids,xs):
    out=list(ids)
    for x in xs: out.extend([x.numerator,x.denominator])
    return line(name,*out)

def rows():
    b,m=SM[:3],SM[3:]
    w=lambda a:sum(t*x for t,x in zip(a,W,strict=True))
    yield frac("one",[],b)
    yield frac("two",[],m)
    yield frac("nul",[sum(W)],[w(b)])
    yield frac("v",[],[w(m[i::3])/b[i] for i in range(3)])
    fields=[(3,2,1),(3,1,-4),(3,1,2),(1,2,-3),(1,1,6)]
    yield frac("gen",[],[sum(V(x,True)[i] for x in fields) for i in range(3)])
    for rep in CAT:
        for kind in "SF":yield frac(kind,rep,V(rep,kind=="F"))
    yield line("chk",0)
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
    "source": "dee3b7cef6019663bc384a9687927255c9e3d35e223c62ceeb6f3e2fb6cfba15",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "elf": "9e45a3c7c5bee6ea0391528a370b8f79e799b13af4e751bb97f3d8a8f41d433a",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "application": "U89_Coefficients"
}
SERIAL="6e1edb5e385b3147a540627f9d1d8a78b232680c6db2fddca2f70b10b9d9ea9e"

if __name__=='__main__':archive(HERE,PINS,list(rows()),SERIAL)
