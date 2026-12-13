"""Independent replay. A big-integer bit plane represents one site across
all legal words. The guest instead evolves one packed word at a time."""
from functools import cache
from itertools import product
from pathlib import Path
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def stack(a,b):
    m,left=a
    n,right=b
    need(len(left)==len(right),'lengths')
    return m+n,tuple(x|(y<<m) for x,y in zip(left,right))


@cache
def words(k,wrap=False):
    """Empty seed is always in the least significant bit."""
    if not k:
        return 1,()
    if k==1:
        return 2,(2,)
    n,one=words(k-1)
    m,two=words(k-3 if wrap else k-2)
    return stack((n,(0,)+one),(m,((1<<m)-1,0)+two+((0,) if wrap else ())))


def code(a,b,c):
    v=''.join(a+b+c)
    w=''.join(a[::-1]+b[::-1]+c[::-1])
    return int(min(v,w),2)


def rev(u):
    s=f'{u:09b}'
    return code(s[6:],s[3:6],s[:3])


def classes(cols,domain):
    def visit(i,k,S):
        if not S:
            return
        if i==9:
            s=f'{k:09b}'
            v=code(s[:3],s[3:6],s[6:])
            sizes[v]=sizes.get(v,0)+S.bit_count()
        else:
            visit(i+1,2*k,S&~cols[i])
            visit(i+1,2*k+1,S&cols[i])
    sizes={}
    visit(0,0,domain)
    need(sum(sizes.values())==domain.bit_count(),'partition')
    return sizes


def tube(n,t,wrap):
    count,b=words(n,wrap)
    domain=(1<<count)-1
    # Remove vacuum on the rings. In the line census all-zero windows
    # embed into longer, nonzero, cyclic sparse words.
    if wrap:
        domain-=1
    a=(0,)*n
    for j in range(1,t+1):
        x=b[-1:] + b + b[:1]
        c=tuple(p^y^(l|r) for p,l,y,r in zip(a,x,x[1:],x[2:]))
        if j>=2 and (wrap or j==t):
            pos=0 if wrap else t
            view=a[pos:pos+3]+b[pos:pos+3]+c[pos:pos+3]
            yield j,classes(view,domain)
        a,b=b,c


def envelope():
    # All width-five pairs satisfying the conserved square condition.
    out=set()
    for pair in product('01',repeat=10):
        a,b=pair[:5],pair[5:]
        if any(a[j]==a[j+1]==b[j]==b[j+1]=='1' for j in range(4)):
            continue
        c=tuple(str((int(a[j])+int(b[j])+int('1' in (b[j-1],b[j+1])))%2)
                for j in (1,2,3))
        out.add(code(a[1:4],b[1:4],c))
    return out


def safe(s):
    return {k for k in s if rev(k) not in s}


def emit(h,s):
    packed=sum(1<<k for k in s)
    return [h,len(s),len(safe(s))]+[(packed>>(16*j))&65535 for j in range(32)]


@cache
def raw():
    envelope_set=envelope()
    rows=[emit(0,envelope_set)]
    observed=set()
    horizons={}
    for h in range(2,14):
        s=next(tube(2*h+3,h,False))[1]
        observed.update(s)
        horizons[h]=observed.copy()
        rows.append(emit(h,observed))
    need(observed==envelope_set and len(observed)==88,'full support')
    rule=safe(horizons[9])
    original=int('101001111',2)
    need(rule=={int(s,8) for s in ('113','215','351','513','517')},'five')
    group={8,10,12,13,14,15}
    six=[set() for _ in range(14)]
    narrow=set()
    good=base=total=0
    for n in range(8,23):
        N=words(n,True)[0]-1
        first=flip=allgood=allbad=edge=0
        for j,counts in tube(n,13,True):
            if n in group:
                six[j].update(counts)
            if n==8 and j<=10:
                narrow.update(counts)
            if j<=9:
                first+=counts.get(original,0)
                flip+=counts.get(rev(original),0)
                allgood+=sum(counts.get(k,0) for k in rule)
                allbad+=sum(counts.get(rev(k),0) for k in rule)
            if j==10:
                edge+=counts.get(rev(original),0)
        rows.append([-n,N,first,flip,allgood,allbad,edge])
        need(75*allgood>=8*N and allbad==flip==0,'coverage')
        need(100*first>=8*N,'original coverage')
        if n==8:
            need(46==N and first==4,'width eight')
        if n==9:
            need(100*first==75*allgood==8*N,'sharp')
        if n in (21,22):
            need(100*first>=8*(N+1),'original induction')
            need(75*allgood>=8*(N+1),'Fibonacci base')
        if n in group:
            good+=allgood*n
            base+=first*n
            total+=8*N*n
    for h in range(2,14):
        six[h]|=six[h-1]
        if h>=9:
            need(six[h]==horizons[h], 'six widths suffice')
            rows.append(emit(100+h,six[h]))
    need(not safe(six[10])&narrow,'no width-eight call')
    need((base,good,total)==(3730,5496,355464),'pooled')
    # Alternating period-four seed. For T=9 and h=1 only rows 2,3 qualify.
    x=[(0,)*8, (1,0)*4]
    for _ in range(7):
        a,b=x[-2:]
        x.append(tuple(a[i]^b[i]^(b[i-1]|b[(i+1)%8]) for i in range(8)))
    need(x[:5]==x[4:] and all(x[2]),'four')
    calls=[]
    for t in (2,3):
        for i in range(8):
            p=code(*[''.join(str(x[r][(i+j)%8]) for j in (-1,0,1))
                     for r in (t-1,t,t+1)])
            if p in (int('720',8),int('027',8)):
                calls.append(p)
    need(calls==[int('720',8)]*4,'eligibility')
    rows.append(emit(108,narrow))
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('VIEWS ')]
    need(rows==list(raw()) and len(rows)==34,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['VIEWS '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 34 exact rows')


if __name__=='__main__':
    replay()
    print([(j,c,s) for j,c,s,*_ in raw() if 2<=j<=13])
    print('PASS 34 rows, all support bits compared, 4 corruptions rejected')
