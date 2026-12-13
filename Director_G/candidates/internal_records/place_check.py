"""Exact orbit tests. Bit i represents site i. No third-party packages."""
import sys
from pathlib import Path


def need(v,msg):
    if not v:
        raise ValueError(msg)

def poly_mod(a,b):
 if not b:raise ZeroDivisionError()
 while a.bit_length()>=b.bit_length():a ^= b<<(a.bit_length()-b.bit_length())
 return a
def pgcd(a,b):
 while b:a,b=b,poly_mod(a,b)
 return a
def mul(a,b,m):
 z=0
 while b:
    bit=b&-b;z^=a<<(bit.bit_length()-1);b-=bit
 return z>>m ^ (z&((1<<m)-1))
def P(t,m):
 u,v=0,2
 for a in bin(t)[2:]:
    h=mul(u,v,m)^2
    if a=='1':u,v=h,mul(v,v,m)
    else:u,v=mul(u,u,m),h
 return u
def order(m):
 k=1
 while pow(2,k,m)!=1:k+=1
 return k
def primes(m):
 p=2
 while p*p<=m:
    if m%p==0:
        yield p
        while m%p==0:m//=p
    p+=1
 if m>1:yield m
def alltest(g,m):
 return all(poly_mod(1+(1<<(m//p)),g)!=0 for p in primes(m))

def pairpower(m,t):
    # T^t = a I + b T in the cyclic polynomial ring
    a,b=1,0
    for bit in bin(t)[2:]:
        c=mul(b,b,m)
        a,b=mul(a,a,m)^c,mul(2,c,m)
        if bit=='1':
            a,b=b,a^mul(2,b,m)
    return a,b

def witness(m,t,j,g):
    from_ring = (1<<m)|1
    # Direct binary elimination on T^t - Z^j I. A component is allowed
    # exactly when it occurs in the combined spatial support of the kernel.
    a,b=pairpower(m,t)
    a ^= 1<<j
    c=a^mul(2,b,m)
    pivots={}
    support=from_ring
    for i in range(2*m):
        x=1<<(i%m)
        e,f=(a,b) if i<m else (b,c)
        v=mul(e,x,m)|(mul(f,x,m)<<m)
        tag=1<<i
        while v and v.bit_length() in pivots:
            h,k=pivots[v.bit_length()]
            v^=h;tag^=k
        if v:
            pivots[v.bit_length()]=v,tag
        else:
            support=pgcd(support,pgcd(tag&((1<<m)-1),tag>>m))
    need(degree_add(support,g)==m and poly_mod(from_ring,support)==0,('kernel',m))
    need(poly_mod(from_ring,g)==0 and pgcd(support,g)==1,('components',m))
def degree_add(x,y):
    return x.bit_length()+y.bit_length()-2

def test(m):
    ell=(1<<(2*order(m)))-1
    need(pairpower(m,ell)==(1,0), ('order',m))
    for p in primes(m):
        t=ell
        while t%p==0:
            t//=p
            s=P(t,m)
            for j in range(m//p,m//2+1,m//p):
                g=pgcd((1<<m)|1,s^(1<<j)^(1<<(m-j)))
                witness(m,t,j,g)
                if alltest(g,m):
                    return False
    return True

def real(m):
    n=(1<<m)-1
    def r(x):
        return ((x<<1)&n)|(x>>(m-1))
    remain=bytearray([1])*(1<<(2*m))
    hist=[0]*(m+1)
    for i in range(len(remain)):
        if not remain[i]:continue
        x,y=i&n,i>>m
        turns={}
        for j in range(m):
            turns[x|(y<<m)]=j
            x,y=r(x),r(y)
        primitive=len(turns)==m
        h=k=0
        while remain[x|(y<<m)]:
            q=x|(y<<m)
            remain[q]=0
            h+=q in turns
            k+=1
            x,y=y,x^r(y)
        need(x|(y<<m)==i,'not a cycle')
        if primitive:
            hist[h]+=k
    return (m,*hist[1:])

def check_shift(m,x,y,t,j):
    n=(1<<m)-1
    def r(x):
        return ((x<<1)&n)|(x>>(m-1))
    a,b=x,y
    for _ in range(t):
        a,b=r(a)^b,a
    orbit=[]
    for _ in range(m):
        orbit.append((x,y))
        x,y=r(x),r(y)
    need(len(set(orbit))==m and (a,b)==orbit[j],('example',m))

def main():
    actual=[tuple(map(int,line.split()[1:])) for line in Path(sys.argv[1]).read_text().splitlines()
            if line.startswith('PLACE ')]
    rows=[real(m) for m in range(2,11)]
    need(actual==rows,('census',actual,rows))
    for m in range(2,102,2):
        a,n=1,m
        while n%2==0:n//=2;a*=2
        d=order(n) if n>1 else 1
        need(pairpower(m,((1<<(2*d))-1)*a//2)==(1<<(m//2),0),('half-turn',m))
    good=[m for m in range(3,102,2) if test(m)]
    need(good==[3,5,11,13,19,29,37,53,59,61,67,83,101],good)
    for m,one,*rest in rows:
        need((m in good)==(not sum(rest)),m)
    check_shift(7,0x69,0x1d,1,3)
    check_shift(21,0x69*16513 ^ 3*299593,0x1d*16513,5,15)
    print('PASS 9 inverse orbit rows including',sum(sum(u[1:]) for u in rows),'primitive pairs')
    print('Even through 100 and odd through 101 via shift powers and kernel tests. Admitting unique addresses:',good)
if __name__=='__main__':
    main()
