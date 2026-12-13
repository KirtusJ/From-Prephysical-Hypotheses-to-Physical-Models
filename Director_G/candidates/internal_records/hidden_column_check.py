"""Group all actual films, keeping only the four visible columns."""
from pathlib import Path
from functools import cache
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def nxt(x,y,n):
    return x^y^sum((bool((y>>((i-1)%n)|y>>((i+1)%n))&1)<<i) for i in range(n))


def cases(n):
    tables = [{} for _ in range(10)]
    def sensors(x):
        return ((x>>1)&3) | ((x>>(n-2))<<2)
    for k in range(4**n):
        x,y = divmod(k,1<<n)
        initial = (x&1)+2*(y&1)
        history = 16*sensors(x)
        for T in range(1,11):
            history |= sensors(y)
            d = tables[T-1]
            mask,count = d.get(history,(0,0))
            d[history] = mask|(1<<initial),count+1
            history <<= 4
            x,y = y,nxt(x,y,n)
    for T,groups in enumerate(tables,1):
        totals = [0,0,0,0]
        for film,(mask,num) in groups.items():
            seen = {j%3 for j in range(1,T) if (film>>(4*(T-j)))&6 != 6}
            forced = bool(mask&5) != bool(mask&10)
            size = mask.bit_count()
            need(size==4>>min(2,len(seen)),'possible pairs')
            need(forced==(0 in seen or {1,2}<=seen),'forced')
            totals[size//2] += num
            totals[3] += forced*num
        need(sum(totals[:3])==4**n,'mass')
        if T==3:
            need(totals[3]*16==9*4**n,'four-row rate')
        if T>=9:
            need(totals[1]==0 and totals[3]==totals[0],'cutoff')
            if n>=7:
                need(totals[2]*4096==49*4**n,'blind fraction')
        yield [n,T,*totals]


def sharp():
    for n in (6,8):
        def film(x):
            v = [x,((1<<n)-1)//3]
            for _ in range(8):
                v.append(nxt(v[-2],v[-1],n))
            return [z>>1 for z in v]
        a,b = film(0),film(1)
        need(a[:9]==b[:9] and a[9]!=b[9],'sharp example')


@cache
def raw():
    return [row for n in range(5,9) for row in cases(n)]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ACCESS ')]
    need(rows==list(raw()) and len(rows)==40,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ACCESS '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 40 exact rows')

if __name__=='__main__':
    sharp()
    replay()
    print('PASS',sum(4**n for n in range(5,9)),'legal starts, T=1..10',raw()[-1])
