"""Exact finite field and cycle checks. No third-party dependencies."""
from pathlib import Path
import sys
from math import prod, isqrt

def need(flag,key):
    if not flag:raise ValueError(key)
# Factors of 2^(m-1)+1. Verified below by trial division and multiplication.
factors={
3:[5],5:[17],11:[5,5,41],13:[17,241],19:[5,13,37,109],29:[17,15790321],
37:[17,241,433,38737],53:[17,858001,308761441],
59:[5,107367629,536903681],61:[17,241,61681,4562284561],
67:[5,13,397,2113,4327489,312709],83:[5,10169,181549,12112549,43249589],
101:[17,401,61681,340801,2787601,3173389601]}
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def base(m):return m>2 and prime(m) and len({pow(2,k,m) for k in range(m-1)})==m-1

def mul(m,a,b):
    x=0
    while b:
        if b&1:x^=a
        a<<=1
        b>>=1
    x=(x&((1<<m)-1))^(x>>m)
    return x^((1<<m)-1) if x>>(m-1) else x

def element(m,c,k):
    # lambda^k = r + s*lambda with lambda^2 = 1 + c*lambda
    r,s=1,0
    for b in bin(k)[2:]:
        sq=mul(m,s,s)
        r,s=mul(m,r,r)^sq,mul(m,c,sq)
        if b=='1':r,s=s,r^mul(m,s,c)
    return r,s

def times(m,z,w):
    a,b=z
    c,d=w
    t=mul(m,b,d)
    return (mul(m,a,c)^t, mul(m,a,d)^mul(m,b,c)^mul(m,2,t))
def power(m,x,r):
    a=(1,0)
    for bit in bin(r)[2:]:
        a=times(m,a,a)
        if bit=='1':a=times(m,a,x)
    return a

def order(m):
    n=(1<<(m-1))+1
    F=factors[m]
    need(base(m) and prod(F)==n and all(map(prime,F)),('parameters',m))
    def one(k):
        z=element(m,2,k)
        need(z==power(m,(0,1),k),('exponent',m,k))
        return z==(1,0)
    need(one(n),'norm group')
    d=n
    for p in F:
        if one(d//p):d//=p
    need(one(d) and all(not one(d//p) for p in set(F) if d%p==0),'order')
    return d

def solve(m,x,N):
    # Gaussian reduction of y^2+zeta*x*y=N+x^2. Return both preimages.
    rows={}
    kernel=[]
    def reduce_col(a,b):
        while a and a.bit_length() in rows:
            v,w=rows[a.bit_length()]
            a,b=a^v,b^w
        return a,b
    for j in range(m-1):
        y=1<<j
        a,b=reduce_col(mul(m,y,y)^mul(m,2,mul(m,x,y)),y)
        if a:rows[a.bit_length()]=(a,b)
        else:kernel.append(b)
    a,b=reduce_col(N^mul(m,x,x),0)
    need(len(kernel)==1,'kernel')
    if a:return []
    return [(b,x),(b^kernel[0],x)]

def even(m,x):
    return x if not x.bit_count()%2 else x^((1<<m)-1)
def missed(m,d):
    # Find a concrete state on the four-target fibre whose orbit misses all.
    N=5
    targets=[]
    for j in range(m):
        x=mul(m,1,1<<j)
        for z in solve(m,x,N):
            need(mul(m,z[0],z[0])^mul(m,x,x)^mul(m,2,mul(m,x,z[0]))==N,'norm')
            targets.append(z)
    need(len(targets)==4,'weight two')
    # The dth powers are constant on multiplier orbits and separate them.
    codes={power(m,z,d) for z in targets}
    for x in range(1,512):
        for z in solve(m,x,N):
            if power(m,z,d) not in codes:
                need(mul(m,z[0],z[0])^mul(m,z[1],z[1])^mul(m,2,mul(m,z[1],z[0]))==N,'witness norm')
                y,x=z
                return even(m,x),even(m,y),len(codes)
    raise ValueError('find witness')

def parameter_test():
    need([m for m in range(3,102) if base(m)]==list(factors),'base list')
    for m in factors:
        n=(1<<(m-1))+1
        d=order(m)
        print('Ring',m,'index',n//d,end='')
        if n>d:
            x,y,codes=missed(m,d)
            if m==83:need((x,y)==(3,0),'two adjacent lights')
            print('  miss',hex(x),hex(y),'target classes',codes)
        else:print()
    return True

def D(m,c,k):
    a,b=0,c
    for digit in bin(k)[2:]:
        mid=mul(m,a,b)^c
        a,b=(mul(m,a,a),mid) if digit=='0' else (mid,mul(m,b,b))
    return a

def hole83():
    d=(2**82+1)//5
    inv=sum(1<<j for j in range(1,83,2))
    need(mul(83,3,inv)==1,'inverse')
    need(D(83,2,d)==0,'trace order')
    a=0x26873a80b1372fea31e9a
    need([D(83,x,d) for x in (inv,inv^1)]==[a,a^1],'two candidates')
    # Independently exclude every slot, even without reducing by the trace.
    need(all(D(83,mul(83,inv,1<<j),d) for j in range(83)),'all sites')
def inverse_scan(m):
    # Invert time: (x,y) -> (y,x+shift(y)). Mark a cycle in a single
    # byte table; no norm calculations enter the time evolution.
    top=1<<m
    seen=bytearray(top*top)
    shift=[((y<<1)%top)|(y>>(m-1)) for y in range(top)]
    dark={top-1-(1<<j):j for j in range(m)}
    prim=ever=events=gap=count=miss=0
    first=-1
    for v in range(top*top):
        if seen[v]:continue
        count+=1
        x,y=v%top,v//top
        w=v
        times=[]
        locs=[]
        length=0
        while not seen[w]:
            seen[w]=1
            if x in dark:
                times.append(length)
                locs.append(dark[x])
            length+=1
            x,y=y,x^shift[y]
            w=x+(y<<m)
        need(w==v,'inverse cycle')
        def periodic(r,k):
            return r==(r<<k)%top+(r>>(m-k))
        primitive=not any(periodic(x,k) and periodic(y,k) for k in range(1,m) if not m%k)
        if primitive:prim+=length
        if times:
            need(primitive,'broken symmetry')
            events+=len(times)
            ever+=length
            gap=max(gap,*[b-a for a,b in zip(times,times[1:]+[length+times[0]])])
        elif primitive:
            miss+=length
            if first<0:first=v
        if base(m) and primitive:
            X=mul(m,x,1)
            Y=mul(m,y,1)
            N=mul(m,X^Y,X^Y)^mul(m,2,mul(m,X,Y))
            tr=[(N>>((2*j+2)%m))&1 ^ (N.bit_count()%2) for j in range(m)]
            need(sorted(locs)==[j for j in range(m) if tr[j] for _ in range(2)],'predicted sites')
    need(ever+miss==prim and events==m*top,'state totals')
    return 'DARK '+' '.join(map(str,[m,count,prim,miss,ever,events,first,gap]))

def past_test(m):
    # Inverse time observation mask and sharp lower witness at site zero.
    bits=(1<<m)-1
    def shift(x):return ((x<<1)&bits)|(x>>(m-1))
    def past(x,y,n):
        h=0
        for _ in range(n):
            h=(h<<1)|(x&1)
            x,y=y,x^shift(y)
        return h
    pivot={}
    for i in range(2*m):
        f=past((1<<i)&bits,(1<<i)>>m,2*m)
        while f and f.bit_length() in pivot:f^=pivot[f.bit_length()]
        need(f,('unobservable',m))
        pivot[f.bit_length()]=f
    dx,dy=0,2
    for _ in range(m-1):dx,dy=shift(dx)^dy,dx
    need(dx>>(m-1)==1 and not dx&1,'front')
    a=bits^1
    b=a^dx
    need(b.bit_count()<m-1,'ambiguous singleton')
    for n in (2*m-1,2*m):
        same=past(a,1^dy,n)==past(b,1,n)
        need(same==(n<2*m),('sharp window',m))

def verify(actual,expected):
    need(len(actual)==10 and actual==expected, 'census mismatch')
if __name__=='__main__':
    parameter_test()
    hole83()
    for m in range(2,102):past_test(m)
    print("Current read rank and sharp same-past witness through 101")
    ans=[inverse_scan(m) for m in range(2,12)]
    for row in ans:print(row)
    for bad in (ans[1:],ans+[ans[0]],ans[::-1],ans[:-1]+[ans[-1]+'0']):
        try:verify(bad,ans)
        except ValueError:continue
        raise ValueError('mutation accepted')
    if len(sys.argv)>1:
        raw=Path(sys.argv[1]).read_text(errors='replace')
        verify([s for s in raw.splitlines() if s.startswith('DARK')],ans)
        print('10 exact inverse census rows matched')
    print('PASS sizes through 101, index-five misses, all 83 site exclusions, inverse scans')
