"""Control. Walk on line, tick = M_V, H, S; V=pi x/4; start (0,+1); weight at site 0 after 8 ticks, exact.
Amplitudes in Z[zeta8] scaled by 2^(t/2); |z|^2 = p + q*sqrt2."""
from fractions import Fraction
def mulz(z,n):
    n%=8; z=list(z)
    for _ in range(n): z=[-z[3],z[0],z[1],z[2]]
    return tuple(z)
def add(u,v): return tuple(a+b for a,b in zip(u,v))
def neg(u): return tuple(-a for a in u)
def n2(z):
    a,b,c,d=z; return (a*a+b*b+c*c+d*d, a*b+b*c+c*d-a*d)
st={(0,1):(1,0,0,0)}
for t in range(8):
    new={}
    for (x,a),z in st.items():
        z=mulz(z,-x)
        new[(x+1,1)]=add(new.get((x+1,1),(0,0,0,0)),z)
        new[(x-1,-1)]=add(new.get((x-1,-1),(0,0,0,0)),z if a==1 else neg(z))
    st=new
w={}
for (x,a),z in st.items():
    p,q=n2(z); u=w.get(x,(0,0)); w[x]=(u[0]+p,u[1]+q)
for x in sorted(w): print(x, w[x], "/256")
print("total",sum(v[0] for v in w.values()),sum(v[1] for v in w.values()))
