"""U45. Lifted pair, positive extensions and a mixed-current control. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U45_Extend"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "4e03b94faabe43bb2483c50eafc0cee95cff502b68e25a5cef88a32f3338f282",
    "source": "17215f41690aad668d6492905bb4634b1d649220b84cafbfe425709235411c92",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def rank(H):
    M=[[F(v) for v in row] for row in H]
    r=0
    for j in range(len(H[0])):
        k=next((i for i in range(r,len(M)) if M[i][j]),None)
        if k is None:
            continue
        M[r],M[k]=M[k],M[r]
        for i in range(r+1,len(M)):
            if M[i][j]:
                z=M[i][j]/M[r][j]
                M[i]=[x-z*y for x,y in zip(M[i],M[r])]
        r+=1
    return r


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def neg(x):
    return tuple(-a for a in x)


def roots8():
    # Doubled coordinates.
    r=set()
    for i,j in combinations(range(8),2):
        for s,t in product((2,-2),repeat=2):
            r.add(tuple(s if x==i else t if x==j else 0 for x in range(8)))
    for n in range(0,9,2):
        for I in combinations(range(8),n):
            r.add(tuple(-1 if i in I else 1 for i in range(8)))
    need(len(r)==240 and {dot(x,x) for x in r}=={8},'roots')
    return r


R=roots8()
def ambient(d,j,parity):
    if -1 in d or sum(t<0 for t in d)!=j:
        return 0
    sizes=[abs(t+1) for t in d]
    count=0
    for u in product(*(range(n) for n in sizes)):
        if (j+sum(u))%2:
            continue
        v=tuple(n-i-1 for i,n in zip(u,sizes))
        if u<v or (u==v and (j+parity)%2==0):
            count+=1
    return count


V1=[[-1,-1,0,2],[-1,-1,2,0],[0,1,-1,0],[0,1,0,-1],[2,0,-1,-1]]
H1=[[0,0,1,1,2],[1,1,-1,-1,-2],[-1,0,-2,0,1],[0,-1,2,0,-1]]
tV=[0]*6+[1,1]
tR=[0]*5+[1,-1,0]

def root(s):
    if len(s)==8:return tuple(1 if i=='+' else -1 for i in s)
    row=[0]*8
    for x in (s[:2],s[2:]):
        row[abs(int(x))-1]=2 if x[0]=='+' else -2
    return tuple(row)


def pad(u):
    return list(u)+[0]*(8-len(u))


V=list(map(pad,zip(*V1)))
H=list(map(pad,H1))
hv=root('++------')
j=root('+3+4')
c,d=map(root,['-5+3','-5+4'])
z=neg(add(add(hv,root('-1+4')),root('-2+3')))
visible=[c,d,z,hv]
hidden=[root(k)for k in ('-1-5','-2+5','--+-+---','++-++---','--++++++',
                           '--+-+-++','++-++-++','--++++--')]+[j]
weights=[visible,hidden[:5]+[j],hidden[:2]+hidden[5:],hidden]
electric=(-1,-1,-1,-1,-1,-5,3,3)
grade_v=(5,0,2,2,1,0,0,0)
grade_h=(-2,0,-1,1,1,-1,0,0)


def close(s):
    acc=set(s)
    while True:
        new={add(i,j)for i,j in combinations(acc,2)}&R
        if new<=acc:return acc
        acc|=new


def product_vec(coeff,s):
    return tuple(dot(coeff,b)for b in zip(*s))


def data(r,sec):
    a,t=(H,tR)if sec else(V,tV)
    deg=tuple(dot(r,d)//2 for d in a)
    return deg,dot(r,t)//2%2


def h1(r,sec):
    deg,p=data(r,sec)
    need(ambient(tuple(z-2 for z in deg),1,p)==0,'no shifted first')
    if r in (j,neg(j)) and sec or r in (hv,neg(hv)) and not sec:
        return 1  # conditional branch hypotheses
    sh=ambient(tuple(z-2 for z in deg),2,p)
    need(not (sh and ambient(deg,2,p)),'no unknown rank')
    return ambient(deg,1,p)+sh


def support(i):
    sec=bool(i)
    s=weights[i]
    g=grade_h if sec else grade_v
    a=H if sec else V
    need(set(s)<=R and [dot(r,g)for r in s]==[2]*(len(s)-1)+[0],'grading')
    K=close(s+[neg(s[-1])])
    pos=K-{s[-1],neg(s[-1])}
    need(all(dot(r,g)>=2 for r in pos),'strictly positive')
    ob={x:h1(neg(x),sec)for x in pos if h1(neg(x),sec)}
    targets=[add(hidden[k],neg(j))for k in (4,7)]+[root('-1-3')]
    mask=sum(1<<u for u,r in enumerate(targets)if r in ob)
    need(ob==({targets[k]:1 for k in range(2)if i&(1<<k)}|
              ({targets[2]:3}if i else{})),'complete obstruction set')
    par={r for r in R if data(r,sec)==((0,)*4,0)}
    keep={r for r in par if not any(add(r,x)in R or add(neg(r),x)in R for x in K)}
    need(all(not dot(r,x)for r in keep for x in K),'orthogonal survivors')
    need(all(not dot(electric,r)for r in visible+V),'electric charge')
    if not sec:
        a0,b0=root('+++++--+'),root('+7-8')
        color={a0,b0,add(a0,b0)}
        need(keep==color|set(map(neg,color)),'color')
        need(rank(visible+[a0,b0,electric,(1,-1,0,0,0,0,0,0)])==8,
             'full Cartan decomposition')
    else:
        full=[root('+6+7'),root('+6-7')]
        for k,y in enumerate(full):
            on=bool(i&(1<<k))
            need((y not in keep)==on,'split pair')
            if on:
                aa=hidden[2+3*k]
                b0=add(aa,neg(y)if dot(aa,y)>0 else y)
                need(b0 in R and rank(s+[b0])==rank(s)+1,'occupied doublet')
                need(len([x for x in par if add(b0,x)in R])==1,'unique preimage')
    span=rank(s)
    inside=sum(rank(s+[r])==span for r in par)
    need(not inside,'no invariant kernel root')
    need(all(h1(r,sec)>0 for r in s),'nonzero inputs')
    need(len(set(data(r,sec)for r in s))==len(s),'input characters')
    need(rank(s+a)-span==1-int(sec),'axion rank')
    return [i,len(s)-1,sum(h1(r,sec)for r in s[:-1]),span,len(K),
            max(dot(r,g)//2 for r in pos),mask,sum(ob.values()),
            len(par),inside,len(keep),rank(s+a)-span]


def monomials(i):
    target=[add(hidden[k],neg(j))for k in (4,7)]+[root('-1-3')]
    y=target[i]
    ht=dot(y,grade_h)//2
    terms=[]
    for t in combinations_with_replacement(range(8),ht):
        rest=add(y,neg(product_vec([t.count(x)for x in range(8)],hidden[:-1])))
        if rank([rest,j])==1:
            need(rest==neg(j),'negative pair')
            terms.append(int(''.join(str(t0+1)for t0 in t)))
    need(terms==[[5],[8],[145,178]][i],'weight monomials')
    return [i,ht,h1(neg(y),True),len(terms),sum(terms)]


def moments():
    rows=[0]*5
    for p,u,v,a,b in product(range(1,4),*(range(4),)*4):
        x=(p,p+u+v+b,0,0)
        N=p+x[1]+a
        y=(p,p,N,N)
        w=(p,p,u,u,2*u,v,v,2*v,0)
        d=(0,1,0,0)
        y1=add(product_vec(y,visible),tuple(2*z for z in product_vec(
            add(x,tuple(a*t for t in d)),V)))
        y2=add(product_vec(w,hidden),tuple(2*z for z in product_vec(
            add(x,tuple(-b*t for t in d)),H)))
        need(not any(y1+y2),'moment residual')
        rows[0]+=1
        rows[1]+=bool(u+v)
        rows[2]+=N
        rows[3]+=any(a0!=N*h0 for a0,h0 in zip(y1,hv))
        rows[4]+=any(a0!=-2*h0 for a0,h0 in zip(y2,H[2]))
    return rows


def mixed():
    f=(1,-1,0,0,0,0,0,0)
    g=(0,0,-1,1,0,0,0,0)
    need(all(dot(f,x)==0 for x in visible),'visible residue')
    need(all(dot(g,x)==0 for x in hidden[:2]+[j]),'hidden control')
    row=[dot(f,x)for x in V]
    need(row==[0,0,-2,2] and all(dot(g,y)==-a for a,y in zip(row,H)),'mixed row')
    need(row[1]==0,'universal cancellation')
    return [sum(map(bool,row)),sum(bool(dot(g,y))for y in hidden)]


def lost(i):
    ortho=[]
    def residual(v):
        for w in ortho:
            v=add(v,tuple(-F(dot(v,w),dot(w,w))*x for x in w))
        return v
    for v in weights[1+i]:
        w=residual(v)
        need(any(w),'independent reference')
        ortho.append(w)
    extra=weights[2-i][2:5]
    missing=[residual(v)for v in extra]
    need(rank(missing)==1 and all(any(v)for v in missing),'new direction')
    unit=tuple(x*F(3,2)for x in missing[0])
    charges=[dot(unit,x)/2 for x in extra]
    need(charges==[2,2,-2] and all(not dot(unit,x)for x in H),'missing weights')
    a=(1,1,2)
    return [i,dot(unit,unit),len(charges),dot(a,charges),
            2*dot(a,[x*x for x in charges])]


def expected():
    out=[]
    def emit(label,x):
        out.append('U45 '+label+' '+' '.join(map(str,x)))
    for i in range(4):emit('roots',support(i))
    for i in range(3):emit('words',monomials(i))
    emit('moments',moments())
    emit('mixed',mixed())
    for i in range(2):emit('lost',lost(i))
    return out+['U45 fail 0']


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    payload = check_receipt(meta,raw)
    trials = [("qemu_reaped", False),("elf","0"*64),("source","0"*64),
              ("kernel","0"*64),("serial","0"*64),("payload",payload[::-1])]
    for key,value in trials:
        try:
            check_receipt({**meta,key:value},raw)
        except ValueError:
            continue
        raise ValueError("damaged receipt accepted")
    return payload


def check_receipt(meta, raw):
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (22712 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U45 ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} payload and 6 receipt mutations.")
    print("PASS U45. Graded extensions, obstructions, mixed charges and moments.")


if __name__=="__main__":
    main()
