"""Additional P72 audit. Python 3.10+. Use sibling dark_check.py for field arithmetic."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import dark_check as f
from dark_check import need

def history(m):
    mask=(1<<m)-1
    def r(x):
        return (x>> (m-1)) | ((x<<1)&mask)
    def past(x,y):
        bits=0
        for k in range(2*m):
            bits |= (x&1)<<k
            x,y=y,x^r(y)
        return bits
    a,b=0,2
    for _ in range(m-1):
        a,b=r(a)^b,a
    u,v=(mask^1,1^b),(mask^1^a,1)
    need(v[0].bit_count()<m-1 and past(*u)^past(*v)==1<<(2*m-1),('front',m))
    if m==11:
        need(u==(0x7fe,0x2a3) and v==(0x3ba,1),'explicit pair')

def exceptional(m):
    d=f.order(m)
    need(5*d==(1<<(m-1))+1,'index')
    # Multiplication and exponentiation in the quadratic extension.
    # Compare d-th powers at every solution for every candidate site.
    def codes(mask):
        norm=f.mul(m,mask,mask)
        s=f.power(m,(0,mask),d)
        hits=[]
        for j in range(m):
            for w in f.solve(m,1<<j,norm):
                hits.append((j,f.power(m,w,d)))
        return s,hits
    # Check every relative distance with a separate matrix-power test.
    for raw in [23]+[1|(1<<i) for i in range(1,m)]:
        inv=1
        for _ in range(m-2):
            inv=f.mul(m,f.mul(m,inv,inv),raw)
        inv=f.mul(m,inv,inv)
        need(f.mul(m,inv,raw)==1,'inverse')
        vals=[]
        for i in range(m):
            if (raw>>i)&1:
                c=f.mul(m,1<<i,inv)
                # u^d + u^-d = trace of multiplication by u^d
                vals.append(f.mul(m,c,f.element(m,c,d)[1]))
        need((0 in vals)==(m==67 and raw!=23),('pair',m,raw))
        if raw==23:
            # Values here are in order i=0,1,2,4, i=j+1 mod m.
            a=0x359c281ba27ebc653 if m==67 else 0x26873a80b1372fea31e9a
            need(vals==[a,a,a^int(m==83),a^1],('residues',m,list(map(hex,vals))))
    for word in (3,23):
        start,targets=codes(word)
        images={v for _,v in targets}
        slots={i for i,_ in targets}
        allow={(i-1)%m for i in range(m) if (word>>i)&1}
        yes=m==67 and word==3
        need(len(targets)==2*len(allow) and slots==allow and
             len(images)==(1 if yes else 4) and (start in images)==yes,('cosets',m,word))
    print('PASS matrix powers and target orbits',m,'order',d,flush=True)

def grouped(m):
    # Only on passing primes. Follow one norm-one orbit. Group X by
    # multiplication by a power of z, using its even binary representative.
    mask=(1<<m)-1
    period=(1<<(m-1))+1
    need(f.order(m)==period,'full orbit')
    groups={}
    x,y=0,mask^1
    for k in range(period):
        if x:
            # Multiplication by powers of z is cyclic rotation.
            key=min(((x<<j)&mask)|(x>>(m-j)) for j in range(m))
            groups.setdefault(key,[]).append(k)
        x,y=(((x<<1)&mask)|(x>>(m-1)))^y,x
    need((x,y)==(0,mask^1) and len(groups)==(period-2)//m,'group count')
    big=ties=total=rows=0
    for times in groups.values():
        for stride in (1,3):
            inv=pow(stride,-1,period)
            ticks=sorted((k*inv)%period for k in times)
            for a,b in zip(ticks,ticks[1:]+[ticks[0]+period]):
                gap=(b-a)*stride
                total+=gap*m
                rows+=1
                if gap>big:
                    big=gap
                    ties=0
                ties+=gap==big
    need(rows==1<<m and total==4**m-4,'sections')
    return total,big,ties

def reverse17():
    # 131,072 independent inverse trajectories represented by bit planes.
    m=17
    n=1<<m
    mask=(1<<n)-1
    x=[0]+[mask]*(m-1)
    y=[mask//((1<<(1<<i))+1) for i in range(m)]
    active=mask
    total=k=0
    while active:
        prev=active.bit_count()
        total+=prev
        x,y=y,[a^b for a,b in zip(x,y[-1:]+y[:-1])]
        lit=active
        once=0
        for v in x:
            once=(once&v)|(lit&~v)
            lit &= v
        active ^= once
        k+=1
        need(k<100000,'cycle cap')
    return total*m,k,prev

def gap(m,prev):
    mask=(1<<m)-1
    x,y=mask^1,prev
    for t in range(1,1000000):
        x,y=(((x<<1)&mask)|(x>>(m-1)))^y,x
        if (mask^x).bit_count()==1:return t
    raise ValueError('cap')

def main(log):
    lines=[tuple(map(int,r.split()[1:])) for r in Path(log).read_text().splitlines() if r.startswith('GAP ')]
    for m in range(2,513):history(m)
    for m in (67,83):exceptional(m)
    need([r[0] for r in lines]==[11,13,17,19],'gap rows')
    for row,y in zip(lines,[0x174,0xc37,0x1738,0x450a5]):
        m,hi,lo,best,first,ties,example=row
        total,g,count=reverse17() if m==17 else grouped(m)
        need((hi,lo,best,ties,example)==(total>>20,total%1048576,g,count,g),('profile',m,total,g,count))
        need(gap(m,y)==gap(m,first)==g,'witness')
        print(m,4**m-4,4**m-4-total,g,count,hex(y),flush=True)
    print('PASS 511 sharp history pairs and 4 recurrence rows')
if __name__=='__main__':
    main(sys.argv[1])
