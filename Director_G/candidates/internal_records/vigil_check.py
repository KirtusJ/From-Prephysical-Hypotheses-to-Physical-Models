"""Event model of the candidate protocol. No cell-by-cell courier simulation."""
from pathlib import Path
from functools import cache
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def trial(bits,spacing):
    n = len(bits)
    live = set(range(n))
    # Each owner reads one new pair of letters per exchange.
    # u = left gap when the first left request lands, if known.
    # v = first right distance found alive, if known.
    # j = exchange number starting at one. Time measured at the owner.
    def fresh(t):
        return [t,1,None,None]

    job = [fresh(0) for i in bits]
    retiring = {}
    locked = set()
    want = [False]*n
    loans,acks = {},{}
    when = 0
    for t in range(24*n**3+100):
        for i in acks.pop(t,[]):
            locked.remove(i)
        incoming = loans.pop(t,[])
        for i,a,h in incoming:
            need(i in live and a in locked,'guarantor')
            if want[i] and i not in locked:
                need(i not in retiring and i!=a,'duplicate retirement')
                retiring[i] = a,h
            else:
                acks.setdefault(t+h,[]).append(a)
        gone = set()
        for i in live:
            if not want[i] and i not in locked and i not in retiring:
                h = 1
                while (i-h)%n not in live:
                    h += 1
                loans.setdefault(t+h,[]).append(((i-h)%n,i,h))
                locked.add(i)
            start,j,u,v = job[i]
            dt = t-start
            if not dt:
                continue
            if u is None and (i-dt)%n in live:
                u = job[i][2] = dt
            if v is None and dt==j and (i+j)%n in live:
                v = job[i][3] = j
            if u is None:
                continue
            # Left reads run far-to-near, right reads near-to-far.
            delay = 2*max(u-j+1,j if v is None or j<=v else 0)
            if dt<delay:
                continue
            need(dt==delay,'exchange endpoint')
            if v is None or j<max(u,v):
                job[i] = [t,j+1,u,v]
                continue
            if i in retiring:
                a,h = retiring.pop(i)
                acks.setdefault(t+h,[]).append(a)
                gone.add(i)
                continue
            a = tuple(bits[(i-k)%n] for k in range(u,0,-1))
            b = tuple(bits[(i+k)%n] for k in range(v))
            want[i] = (u,a)<(v,b)
            job[i] = fresh(t)
        if gone:
            when = t+1
            live -= gone
        need(live and len(live)>=n//spacing,'wipeout')
        if len(live)==n//spacing:
            need(all((i+spacing)%n in live for i in live),'periodic copies')
            return when,sum(1<<i for i in live)
    raise ValueError('reference did not form')


def bits(x,n):
    return tuple((x>>j)&1 for j in range(n))


def rotations(x,n):
    a = bits(x,n)
    return {a[j:]+a[:j] for j in range(n)}


@cache
def raw():
    rows = []
    for n in range(1,13):
        seen = set()
        data = {}
        prim = peak = total = mass = 0
        for x in range(1<<n):
            a = bits(x,n)
            if a in seen:
                continue
            orbit = rotations(x,n)
            seen.update(orbit)
            p = len(orbit)
            t,y = trial(a,p)
            for j in range(p):
                z = (x>>j) | ((x%(1<<j))<<(n-j))
                b = (y>>j) | ((y%(1<<j))<<(n-j))
                data[z] = t,b
            prim += n if p==n else 0
            peak = max(peak,t)
            total += p*t
            mass += (1<<n)-1  # orbit has exactly one leader per primitive block
        need(len(seen)==1<<n,'coverage')
        digest = 1
        for z in range(1<<n):
            t,y = data[z]
            digest = (131*digest+31*t+y)%65521
        rows.append([n,1<<n,prim,peak,total,mass,digest])
    for x in [int('000001001001101',2),int('001010010100111',2)]:
        p = len(rotations(x,15))
        t,y = trial(bits(x,15),p)
        rows.append([15,x,p,t,y,0,0])
    for n in range(16,25):
        alt = (1<<n)//3
        peak = total = 0
        digest = 1
        for x in (1,alt,alt^4,((1<<n)-1)^1,0x5c57e3%(1<<n)):
            t,y = trial(bits(x,n),len(rotations(x,n)))
            peak = max(peak,t)
            total += t
            digest = (131*digest+31*t+y)%65521
        rows.append([n,5,peak,total,digest,0,0])
    return rows
def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('VIGIL ')]
    need(rows==list(raw()) and len(rows)==23,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['VIGIL '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 23 exact rows')
if __name__=='__main__':
    replay()
    print("PASS independent candidate timings, periods and adversarial survivors")
