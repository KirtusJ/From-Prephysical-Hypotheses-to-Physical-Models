"""Independent column enumeration and simultaneous moment tests."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

here=Path(__file__).resolve().parent
app='Q25D_Search'
tag='Q25D'


def need(ok,detail):
    if not ok:
        raise RuntimeError(detail)


from collections import Counter
from itertools import combinations, permutations
from math import prod, isqrt


def index(k):
    return 2*sum(prod(p) for p in combinations(k,3))


def sq(col):
    return sum(t*t for t in col)


def det(k):
    a,b,c=k[:3]
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def canonical(k):
    return min(tuple(sorted(tuple(row[i] for i in p) for row in k))
               for p in permutations(range(4)))


def vector_tests(K):
    s=tuple(map(sq,zip(*K)))
    t=tuple(12-a for a in s)
    if s[0]==12:
        need(0 not in t[1:], K)
        # Non-square product forces non-collinearity of the hidden columns.
        independent=any(isqrt(x*y)**2!=x*y for x,y in combinations(t[1:],2))
        if not independent:
            need(t[1:]==(6,6,6),K)
            need(all(sum(p)!=0 for p in product((-1,1),repeat=3)), K)
        if det(K):
            return len(set(s[1:]))==1
        # Even with a repeated summand these differences are common directions.
        if s==(12,6,2,8):
            return True
        a=K[1]
        v=next(tuple(x-y for x,y in zip(a,r)) for r in K[2:]
               if a!=r and sum((x-y)*b for x,y,b in zip(a,r,s))!=0)
        need(v[0]==0 and sum(v)==0,K)
        return False
    if det(K):
        exceptional=[i for i,w in enumerate(s) if s.count(w)==1]
        need(len(exceptional)==1 and t[exceptional[0]]>0,K)
        return False
    need((0,0,0,0) in K and s==(6,0,6,6),K)
    return True


def samples():
    raw=list(product(range(-3,4),repeat=4))
    pool=[a for a in raw if not sum(a) and index(a) in (0,-4,-8,-12)]
    need(len(pool)==175,'pool')
    idx={k:i for i,k in enumerate(pool)}
    cols={u for u in raw if not sum(u) and sq(u)<=12}
    out=set()
    for a,b,c in product(cols,repeat=3):
        d=tuple(-x-y-z for x,y,z in zip(a,b,c))
        if d not in cols:
            continue
        k=tuple(sorted(zip(a,b,c,d)))
        if all(r in idx for r in k) and sum(map(index,k))==-12:
            out.add(k)
    cases=Counter(map(canonical,out))
    need(len(cases)==15 and sum(cases.values())==328,'orbits')
    allowed={p:m for p,m in cases.items() if vector_tests(p)}
    U1=((0,-2,1,1),(0,1,-2,1),(0,1,1,-2))
    U2=((-1,1,-2,2),(-1,1,1,-1),(0,1,0,-1),(2,-3,1,0))
    need(len(allowed)==3 and sum(allowed.values())==52,'split choices')
    for k,m in allowed.items():
        s=tuple(map(sq,zip(*k)))
        zero=(0,0,0,0) in k
        U3=((0,-2,2,0),(0,0,-1,1),(0,0,1,-1),(0,1,-2,1),(0,1,0,-1))
        h=U2 if zero else U3 if s==(12,6,2,8) else U1
        need(all(sum(v)==0 for v in [*h,*list(zip(*h))]),'balanced')
        need(all(sq(v)==12 for v in zip(*(k+h))),'Bianchi')
        delta=tuple(sum(s)-12-2*a for a in s)
        shift=delta if zero else tuple(a+24*(i==0) for i,a in enumerate(delta)) if h==U3 else tuple(-a for a in delta)
        for rows,sg in ((k,1),(h,-1)):
            need(all(sum(a*(b+sg*d) for a,b,d in zip(row,shift,delta))==0 for row in rows),'slope')
        need((m==4 and s==(6,0,6,6) and sorted(map(index,k))==[-4,-4,-4,0])
             if zero else (m==24 and s in ((12,6,6,6),(12,6,2,8)) and sorted(map(index,k))==[-12,0,0,0]),'families')
    for k in sorted(out):
        yield [*map(idx.get,k[:3]),-index(k[3])//4,det(k),*map(sq,zip(*k))]


def compare(line,fields):
    need(line.split()==[tag,*map(str,fields)],fields[:4])


def main():
    path = here / 'logs' / app
    row = json.loads(path.with_suffix('.json').read_bytes())
    serial = path.with_suffix('.serial').read_bytes()
    need(row['serial'] == sha256(serial).hexdigest(), 'serial digest')
    need(row['source'] == sha256((here/(app+'.c')).read_bytes()).hexdigest(), 'source')
    need(row['application'] == app and row['qemu_reaped'] is True, 'receipt')
    body = serial.decode('utf-8',errors='replace')
    need('Research ended DONE: exit 0 ' in body and 'ended FAULT' not in body, 'exit')
    need('SHA-256 '+row['elf']+')' in body and row['kernel']+' (measured; equal' in body, 'measurements')
    out = [s for s in body.splitlines() if s.startswith(tag+' ')]
    cs = list(samples())
    need(out == row['payload'] and out[-1] == tag+' fail 0', 'rows')
    changed=0
    for line,coord in zip(out[:-1],cs,strict=True):
        compare(line,coord)
        for j in range(1,len(coord)+1):
            fields=line.split()
            fields[j]=str(int(fields[j])+1)
            try:
                compare(' '.join(fields),coord)
            except RuntimeError:
                changed+=1
            else:
                raise RuntimeError(('accepted',coord,j))
    need(len(cs)==328 and changed==2952,'coverage')
    print('PASS Q25.D 328 charge records and 15 orbits, 2952 mutations rejected')


if __name__=='__main__':
    main()
