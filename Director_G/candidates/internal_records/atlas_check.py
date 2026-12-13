"""Whole-word / colored-isomorphism audit of atlas.c, standard library only.
Run with -IBO from any directory. Optional argument is the guest or host output.
Use the sibling P67 and P69 Python programs for frame and event reconstruction.
"""
from pathlib import Path
import sys
from math import gcd
from functools import cache

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from unmarked_check import graph, walk, change
from vigil_check import trial

def need(ok,why):
    if not ok:raise ValueError(why)

def geometry():
    a=graph()
    for s in range(16):
        yield [row[:] for row in a]
        for t in range(3):change(a,t)
    need(a==graph(),'period')

def lift(g,m):
    return [[j+16*((i//16+d)%m) for i in range(16*m) for j,d in [row[i%16]]] for row in g]

# Every possible image of a single root. A color-preserving bijection is forced
# along each path. Discard an image at the first inconsistent closing edge.
def automorphisms(g,root):
    n=len(g[0])
    for y in range(n):
        p=[-1]*n
        p[root]=y
        queue=[root]
        ok=True
        for x in queue:
            for row in g:
                a,b=row[x],row[p[x]]
                if p[a]==-1:
                    p[a]=b
                    queue.append(a)
                if p[a]!=b:
                    ok=False
                    break
            if not ok:break
        if ok:
            need(sorted(p)==list(range(n)),'permutation')
            yield p

def table(g,m):
    n=16*m
    def go(i,w):
        for c in w:i=g[int(c)][i]
        return i
    a=[i for i in range(n) if go(i,'012120')==i]
    need(len(a)==4*m,'anchors')
    u=['','020','0120','010']
    d=['','0','2','20']
    read={i:[go(i,w+s) for w in u for s in d] for i in a}
    turn={i:go(i,'02021021') for i in a}
    cycles=[]
    seen=set()
    for i in a:
        if i in seen:continue
        c=[]
        while i not in seen:
            c.append(i)
            seen.add(i)
            i=turn[i]
        need(i==c[0] and len(c)==m,'cycle')
        cycles.append(c)
    perms=list(automorphisms(g,a[0]))
    need(sorted(p[a[0]] for p in perms)==a,'color automorphism orbit')
    for p in perms:
        for x in a:
            need([p[j] for j in read[x]]==read[p[x]] and p[turn[x]]==turn[p[x]],'equivariance')
    return a,read,turn,cycles,perms

@cache
def winners(tape):
    m=len(tape)
    p=next(i for i in range(1,m+1) if tape==tape[i:]+tape[:i])
    end,mask=trial(tape,p)
    return p,end,tuple(i for i in range(m) if (mask>>i)&1)

def observe(m,tbl,bits):
    a,read,turn,cycles,perms=tbl
    word={x:sum(bits[i]<<(15-j) for j,i in enumerate(row)) for x,row in read.items()}
    ss={}
    periods=set()
    last=0
    for c in cycles:
        v=tuple(word[x] for x in c)
        p,t,marks=winners(v)
        periods.add(p)
        last=max(last,t)
        for h in marks:ss[c[h]]=v[h:]+v[:h]
    need(len(periods)==1,'unequal periods')
    best=min(ss.values())
    hit={i for i,v in ss.items() if v==best}
    x=min(hit)
    orbit={f[x] for f in perms if all(bits[k]==bits[y] for k,y in enumerate(f))}
    need(orbit==hit,'colored orbit')
    return last,sum(1<<a.index(i) for i in hit),len(hit)

@cache
def mu(n):
    return 1 if n==1 else -sum(mu(d) for d in range(1,n) if n%d==0)

def rigid(m,q):
    g=gcd(2,m)
    return sum(mu(m//d)*(q**(4*d)-(2*m+g)*q**(2*d)+2*m*g*q**d)
               for d in range(1,m+1) if m%d==0)

def testword(m,t,tbl):
    a,read,turn,_,_=tbl
    seed=1234+m*17+t
    b=[]
    for j in range(16*m):
        seed=(1664525*seed+1013904223)%(1<<32)
        b.append(0 if t<5 else (j//16+j%16)%2 if t==5 else seed>>31)
    if t==1:b[read[a[0]][2]]=1
    if 2<=t<=4:
        y=read[a[0]][4*(t-1)]
        for _ in range(m//2+1):y=turn[y]
        b[read[a[0]][1]]=b[read[y][1]]=1
    if t==6:b=b[:16]*m
    return b

def carry(frames):
    # Independent reconstruction at every starting phase in the integer lift.
    schedule='0031033311201222'
    words=['02021021','12012020','10210202','20201201']
    checked=broken=half=0
    for t,g in enumerate(frames):
        for i in range(16):
            x=(i,0)
            if walk(g,x,'012120')!=x:continue
            bit=int(walk(g,x,'010121')==x)
            dest=walk(g,x,words[0])
            for d in range(16):
                h=frames[(t+d)%16]
                r=int(schedule[(bit+d)%16])
                need(walk(h,x,words[r])==dest,'moving step')
                need(walk(h,dest,words[r^1])==x,'moving return')
                broken+=walk(h,x,words[0])!=dest
                if d==8:
                    need(walk(h,x,words[0])==(i,-dest[1]),'reversal')
                    half+=1
                checked+=1
    print('Ports, wrong if held fixed, reversed at 8:',checked,broken,half)
    need(checked==1024 and half==64 and broken>0,'negative schedule')

def pulse_test():
    # Adversarial incoming pulses, *all* independent offsets relative
    # to the receiver, incorrect initial buffers and communication overlap.
    trials=bad=0
    for p in range(1,18):
        for a in range(p):
            for c in range(p):
                bad+=not any((2*t-a)%p==0 for t in range(p))
                src=[(j-c)%p for j in range(p)]
                ac=[-1]*p
                answer=[-2]*p
                f=h=[True]*p
                l=r=[True]*p
                for t in range(6*p+2):
                    nxt,read=[False]*p,[False]*p
                    tmp=ac[:]
                    for j in range(p):
                        i=(t-j)%p
                        nxt[j]=(j==c) if i==a else h[j]
                        read[j]=(i==a) if not j else r[j]
                        if nxt[j]:tmp[i]=src[j]
                        if read[j]:answer[j]=ac[i]
                    ac=tmp
                    f,h=nxt,f[-1:]+f[:-1]
                    l,r=read,l[-1:]+l[:-1]
                need(answer==list(range(p)),('relay',p,a,c))
                trials+=1
    need(bad>0,'parity control')
    print('All offset pairs through 17, old lane misses:',trials,bad)

def lines():
    frames=list(geometry())
    for m in range(1,17):
        for t,g in enumerate(frames):
            tbl=table(lift(g,m),m)
            if t==0 and m<=3:
                total=1<<(4*m)
                mix=1
                unique=peak=0
                for z in range(total):
                    b=[0]*(16*m)
                    for j,x in enumerate(tbl[0]):b[x]=(z>>j)&1
                    last,mask,size=observe(m,tbl,b)
                    unique+=size==1
                    peak=max(peak,last)
                    mix=(131*mix+17*last+mask)%65521
                need(unique==rigid(m,2),'mobius census')
                yield f'CENSUS {m} {total} {unique} {peak} {mix}'
            last,mask,size=observe(m,tbl,testword(m,t,tbl))
            if t==0:need(size==4*m,'blank graph')
            if t==1:need(size==1,'unique off anchor')
            if t in (2,3):need(size==2,'shift and flip')
            yield 'ATLAS '+' '.join(map(str,[m,t,last]+[(mask>>(16*i))&65535 for i in range(4)]))

def compare(rows,ans):
    need(len(rows)==len(ans)==259,'row count')
    for x,y in zip(rows,ans):need(x==y,(x,y))
def replay():
    carry(list(geometry()))
    pulse_test()
    ans=list(lines())
    a=table(lift(graph(),1),1)
    total=sum(observe(1,a,[(x>>j)&1 for j in range(16)])[2]==1 for x in range(1<<16))
    need(total==rigid(1,16)==64800,'full one-sheet count')
    print('Full one-sheet rigid labels',total)
    print(*[x for x in ans if x.startswith('CENSUS')],sep='\n')
    for rows in [ans[1:],ans[::-1],ans+ans[:1],ans[:-1]+[ans[-1]+'0']]:
        try:compare(rows,ans)
        except ValueError:continue
        raise ValueError('accepted mutation')
    if len(sys.argv)>1:
        rows=Path(sys.argv[1]).read_text(errors='replace').splitlines()
        if any(r.startswith(('WORDS ','EXTRA ','CENSUS 4 ')) for r in rows):
            import timing_check
            timing_check.audit(sys.argv[1])
        else:
            compare([r for r in rows if r.startswith(('ATLAS','CENSUS'))],ans)
            print('259 legacy guest or host rows matched')
    print('PASS all graph symmetry, word and timing checks')

if __name__=='__main__':replay()
