"""U84. Independent reconstruction from the U83 weights and exact two-loop formula."""
from pathlib import Path
import runpy

HERE=Path(__file__).resolve().parent
w=runpy.run_path(str(HERE.parent/"U83"/"verify.py"))
need,archive=w["need"],w["archive"]
PROJ=(115,-333,218)


def dot(u,v):return sum(x*y for x,y in zip(u,v,strict=True))


def wv(m,z=PROJ):
    return tuple(dot(m[j::3],z) for j in range(3))


def scale(reg):
    # Indices from traces of Cartan squares. d(G) T(R) = dim(R) C(R).
    irrep,B,z,weights=reg
    dim=len(weights)
    result=[]
    for i,a in enumerate(B):
        for j,b in enumerate(B):
            u,r=divmod(a*b*(1,3,8)[j],4*dim)
            need(r==0,"scaled Casimir")
            result.append(u+(50*(0,2,3)[i]*a if i==j else 0))
    return tuple(result)


def cone(maxindex,known):
    # Unbounded knapsack by type, preserving multiplicities of coincidences.
    by={0:[(0,)*9]}
    for b in sorted(known):
        for index in range(b,maxindex+1,120):
            for m in by.get(index-b,[]):
                by.setdefault(index,[]).append(w["add"](known[b],m))
    return by


def experiment():
    states,sets=w["combinations"]()
    mats=list(map(scale,states))
    gen=[scale(w["unit"](*g)) for g in w["GEN"]]
    genmat=tuple(sum(x)//2 for x in zip(*gen))
    need(all(sum(x)%2==0 for x in zip(*gen)),"one generation")
    results=[]
    known={}
    for p in sets:
        B=sum(states[i][1][0] for i in p)
        m=tuple(sum(t) for t in zip(*(mats[i] for i in p)))
        z=all(states[i][2] for i in p)
        ok=False
        if z:
            bag=w["Counter"](v for i in p for v in states[i][3])
            ok=w["classify"](bag,B)[0]
            if ok: known[B]=m
        results.append((p,B,m,z,ok))
    need(set(known)=={120,360,600,840},"complete")
    return genmat,known,results


def calculate():
    genmat,known,results=experiment()
    def line(kind,*a):return "U84 "+kind+" "+" ".join(map(str,a))
    rows=[line("gen",*genmat)]
    for b in (120,360,840,600):
        m=known[b]
        rows.append(line("mat",b,*m,*wv(m)))
    candidates=cone(max(b for p,b,m,z,ok in results),known)
    total=qcount=zw=zs=aw=az=control=checksum=0
    for p,b,m,z,ok in results:
        total+=1
        qcount+=z
        options=candidates.get(b,[])
        nmatch=options.count(m)
        distance=[sum(abs(d) for d in w["sub"](wv(m),wv(other))) for other in options]
        nweak=distance.count(0)
        if z:rows.append(line("z",b,int(ok),*wv(m),len(options),nmatch,nweak,min(distance,default=-1)))
        if ok:control+=int(nmatch>0)
        else:
            aw+=int(nweak>0)
            az+=int(nmatch>0)
            if z:
                zw+=int(nweak>0)
                zs+=int(nmatch>0)
        i,j,k=w["padded"](p)
        checksum=(1000003*checksum+160000*i+400*j+k)%(2**30)
    count=(total,qcount,zw,zs,aw,az,control,checksum)
    need(count==(197,13,0,0,8,8,4,28659911),"counts")
    rows.extend([line("count",*count),"U84 fail 0"])
    return rows

PINS={
    "source": "0e3efc87be8d9cd99df9fb821b4c789de1cb5be58a09292dd8eb1832e478127a",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "elf": "1d7b2a4ba849d6a229b5d6fedc67b82d80b4f528a9863d7d83d5a457cf752eab",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "application": "U84_Matrices"
}
SERIAL="9e823a6d3e91ef320a40afef28bbc5a3a9cd9e468eee4c448cf0800d513cc079"


if __name__=="__main__":
    need(sum(PROJ)==0 and dot(PROJ,(123,-95,-210))==0,"baseline")
    archive(HERE,PINS,calculate(),SERIAL)
    print("No projected matches for the nine additional quotient sets. Eight full matches outside it.")
