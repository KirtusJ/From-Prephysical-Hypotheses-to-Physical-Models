"""U23B. Grading, color quotients and weak selection tests. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter, defaultdict
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U23B_Grades"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "c74fa64e2bfdd1069bae874ed166574f876fb593f7a12f8b24f4c7e6a9d17bdb",
    "source": "4134d0601d0a751107cf1198b155f2d855308aca06301e33b4f0c42e99600e4d",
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


def det(M):
    if not M:
        return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]])
               for j,x in enumerate(M[0]) if x)



def roots():
    # Integer coordinates in three fundamental weight frames, scaled by six.
    def weight(dim,i):
        return tuple(6*int(j==i)-6//dim for j in range(dim))
    def add(*args):
        return tuple(map(sum,zip(*args)))
    def neg(x):
        return tuple(-a for a in x)
    def axis(d,i):
        return tuple(a for k in (6,3,2) for a in (weight(k,i) if k==d else (0,)*k))
    simple=[tuple(axis(n,i) for i in range(n)) for n in (6,3,2)]
    V,C,A=simple
    X={add(u,neg(v)) for group in simple for u,v in permutations(group,2)}
    Q=[add(t,c,a) for t,c,a in product(V,C,A)]
    D=[add(b,d,neg(c)) for b,d in combinations(V,2) for c in C]
    H=[add(*triple,a) for triple in combinations(V,3) for a in A]
    X.update(Q+D+H+list(map(neg,Q+D)))
    need(len(X)==240 and rank(list(X))==8,'roots')
    for x,y in product(X,repeat=2):
        norm=sum(a*b for a,b in zip(x,y))
        need(norm%36==0 and (x!=y or norm==72),'norm')
        need(tuple(b-(norm//36)*a for a,b in zip(x,y)) in X,'reflection')
    # Keep the centralizer of color, or select one weight of C.
    center=[x for x in X if not any(x[6:9])]
    c=[x for x in X if x[6:9]==(4,-2,-2)]
    need(len(center)==72 and len(c)==27,'subsystems')
    # Necessary individual root paths in the formal split exchange.
    # These test Lie algebra channels only, without form representatives.
    p=add(V[3],neg(V[1]))
    e=add(V[4],neg(V[3]))
    r=add(V[4],neg(V[5]))
    anti=add(V[0],V[1],neg(C[0]))
    T=[add(neg(V[j]),neg(V[4]),C[j]) for j in range(3)]
    q=add(V[4],C[0],A[0])
    L=add(V[1],V[2],V[5],A[1])
    for z in [p,e,r,anti,q,L,*T,add(p,anti),add(e,T[0]),add(q,L),add(r,T[1])]:
        need(z in X,'root path')
    need(add(p,anti)==neg(add(e,T[0]))==neg(add(q,L)),'two joins')
    need(add(e,T[0],r,T[1])==neg(T[2]),'third join')
    need(add(q,add(V[1],V[2],V[5],A[0])) not in X,'weak control')
    return X,center,c


cases=[(-1,0,3,0,-2),(-1,2,3,-2,0),(-1,0,1,2,0),(-1,0,3,0,-2)]


def split(k,frames):
    X,center,c=frames
    e,m,n,r,w=cases[k]
    need(3*e+m+n+r==0,'trace')
    a=(e,e,e,m,n,r,0,0,0,w,-w)
    g=defaultdict(lambda:[0]*7)
    # Root-system ranks and fiber dimensions, including the Cartans.
    g[0][0]=(6,8,8,0)[k]
    for x in (center,X,X,c)[k]:
        v=sum(i*j for i,j in zip(x,a))
        need(v%6==0,'integral grade')
        g[v//6][0]+=1
    if k!=3:
        g[0][1]=g[0][4]=4 if k==0 else 12
        for v in [2*w,-2*w]:
            g[v][1]+=1
            g[v][4]+=1

    # Independent list of nonzero H^1 inputs from the forward construction.
    # Upper case inside a word is a dual, lower case a primal.
    d={'E':e,'M':m,'N':n,'R':r,'+':w,'-':-w}
    d.update({x.lower():-d[x] for x in 'EMNR'})
    def grades(t):
        return sum(d[a] for a in t),sum(a.upper() in 'EN' for a in t)%2

    def put(t,b,coh=1):
        j,p=grades(t)
        g[j][coh+1]+=b
        g[j][coh+4]+=b*p
    if k!=3:
        for t,b in {'Ee':10,'Me':3,'Ne':10,'En':1,'Nm':16,'Nr':2,'Mr':1}.items():
            put(t,b)
        s=int(k==1)
        for sign in '+-':
            for t,b in {'EEM':3+s,'ENR':3+s,'EER':4-s,'EMN':1-s}.items():
                put(t+sign,b)
        if k!=0:
            for t in ['N+','N-','NR','EN','en','EE']:
                put(t,9)
        for j in list(g):
            g[j][3],g[j][6]=g[-j][2],g[-j][5]
    else:
        for t in ['N+','N-','en']:
            put(t,3)
        for t in ['nr','ee','en']:
            put(t,3,2)
    return {j:v for j,v in g.items() if any(v)}


def shapes():
    # Generate multisets of nonzero-grade slots below the output.
    z={'e':(1,0,0),'U':(1,-1,-4),'D':(2,-1,2),'p':(3,0,0),'Q':(3,1,1)}
    outputs=[(2,-1,2),(2,1,-2),(4,0,3)]
    out=[]
    for l in range(2,5):
        for species in combinations_with_replacement(z,l):
            h,c,y=(sum(x) for x in zip(*(z[i] for i in species)))
            for g,f,t in outputs:
                if h!=g or (c-f)%3:
                    continue
                need((t-y)%3==0,'weak balance')
                a=(t-y)//3
                r=species.count('Q')+int(t==3)
                need(a>=r,'surplus')
                # At the extremal weight for a common upper component,
                # each L and each other doublet must use its lower component.
                out.append([g,f]+[species.count(i) for i in z]+[a,r,int(a==r)])
    return sorted(out)


def ward():
    a=[[1,2,1],[0,1,3],[2,-1,2],[-1,1,2]]
    for bad in range(2):
        b=a if bad==0 else [[x,y,x+y] for x,y,_ in a]
        gram=[[sum(x[i]*x[j] for x in b) for i in range(3)] for j in range(3)]
        pivot=rank([row+[int(i==3)] for i,row in enumerate(b)])==4
        need(rank(b)==3-bad and pivot==(not bad),'Serre control')
        cofactor=[(-1)**i * det(b[:i]+b[i+1:]) for i in range(4)]
        pairing=[sum(x*y for x,y in zip(cofactor,col)) for col in zip(*b)]
        need(not any(pairing),'Ward projection')
        yield [bad,det(gram),int(pivot)]+pairing


def lower():
    charges=dict(Q=1,U=-4,D=2,L=-3,B=-3,H=3,R=6,S=0)
    for n in (6,7):
        hits=[]
        for x in combinations_with_replacement(charges,n):
            y=Counter(x)
            if y['Q']+y['U']+y['D']<3 or (y['Q']-y['U']-y['D'])%3:
                continue
            if y['L']<2 or not y['R'] or sum(charges[t] for t in x):
                continue
            a=sum(y[t] for t in 'QLBH')
            hits.append((a%2==0 and 2*y['L']<=a,y==Counter("QQQLLLR")))
        yield [n,len(hits),sum(v for v,_ in hits),sum(t for v,t in hits if v)]


def controls():
    # SU(2) can contract two independent upper flavors. In a rank-one
    # family all epsilon pairings vanish and the excess test is sharper.
    need(det([[1,0],[0,1]])==1 and det([[1,2],[3,6]])==0,'polarizations')
    # Nonzero formal degree-seven invariant after contraction with L.
    L=[1,2]
    q=[[[0,int(i==j)] for j in range(3)] for i in range(3)]
    pairing=[[det([L,t]) for t in a] for a in q]
    need(det(pairing)==1 and det(pairing[:2]+[pairing[1]])==0,'determinant')
    # At the naive charge level both tree terms remain possible.
    need(1-4+2*3-3==1+2+3-2*3==0,'quintics')
    # Split torus check on generators, plus the formal massive elimination.
    for x,m,n in [(1,0,0),(0,1,0),(0,0,1)]:
        r=-3*x-m-n
        A,T,Q,L=2*x,-x-n,n,2*x+r
        p,e,rN=m-x,n-m,n-r
        need(p+e+A+T==p+A+Q+L==rN+e+3*T==0,'formal weights')
    for e in (F(1),F(-2,7)):
        T=[[-q/e for q in a] for a in pairing]
        need(e*det(T)==-1/e**2,'mass elimination')
    # Positive chart after passing to K, independent tangent accounting.
    need(12+1+2*(1+3)+3*(3+3)+6*3+25+2-1==83,'supported family')
    need(94-6-1-2==85 and 57-7-2==48 and 119-2*16-2==85,'slice ranks')
    need(list(lower())[0][2]==0 and list(lower())[1][3]==1,'leading filter')


def expected():
    rows=[]
    def emit(k,*values):
        rows.append('U23B '+k+' '+' '.join(map(str,values)))
    frames=roots()
    for k in range(4):
        g=split(k,frames)
        sums=list(map(sum,zip(*g.values())))
        need(sums[:5]==([78,6,65,65,6],[248,14,119,119,14],
                        [248,14,119,119,14],[27,0,9,9,0])[k],'totals')
        def total(col,test):
            return sum(v[col] for j,v in g.items() if test(j))
        pos=lambda j:j>=0
        neg=lambda j:j<0
        need(total(2,pos)==[57,94,100,6][k],'nonnegative H1')
        if k==3:
            need(total(3,neg)==6 and g[-2][5:]==[0,0] and g[-3][2]==0,'C quotient')
        else:
            need(g[0][5:]==[0,0],'Levi parity')
            if k!=2:
                need(all(v[3]==0 or j in ([0,4] if k==0 else [0,2,4])
                         for j,v in g.items() if j>=0),'outputs')
                need(all(v[5:]==[0,0] for j,v in g.items() if j>=0 and v[3]),'parity')
        for j,v in sorted(g.items()):
            emit('grade',k,j,*v)
    z=shapes()
    need(len(z)==7 and [x[-1] for x in z if x[0]==2]==[0,0],'selection')
    for row in z:
        emit('shape',*row)
    for row in ward():
        emit('ward',*row)
    for row in lower():
        emit('lower',*row)
    return rows+['U23B fail 0']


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
    need(s.count("starting Research (14552 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U23B ")]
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
    controls()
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
    print("PASS U23B. Grading, color quotient and weak selection tests.")


if __name__=="__main__":
    main()
