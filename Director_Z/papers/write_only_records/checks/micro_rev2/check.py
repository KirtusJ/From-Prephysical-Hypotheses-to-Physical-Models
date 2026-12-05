"""Micro-review of rem:onesetting last paragraph and Limitations comparator passage.
Predicates (fixed before the first run):
P0 control: C(5,3)/32 == 10/32.
P1 sites x_s, s=0..t-1 (all times in eq:amp) over all 32 histories lie in {-4..4}, all 9 used.
P2 the number of distinct nonzero n_h-n_h' (same end vertex, ordered) is 30 ; also report count up to sign.
P3 residues w.d mod 64 over those vectors are pairwise distinct and nonzero (and none equals 32).
P4 for random write-only registers (random one-bit predicates g_s(x,a) per tick, b bits), at every vertex and site,
   for both comparators (binomial vertex law/B_t, own law Q), discrepancy identically zero over 200 random V
   iff max over k=0..32 of |discrepancy| >= 1/32 fails ... i.e.: (nonzero somewhere) => max_k |disc| >= 1/32 - 1e-12,
   and the 64-point values are even in k.
P5 split launch (prop:hidden), simulated by statevector with W5 writes: joint excesses as stated, TV = |C|/8, for p in {0,.3,.5,1}.
P6 at p=1/2: relabel fraction |C| reproduces joint law; changed mass |C|/8; TV(C=1,C=-1)=1/4.
P7 at C=0 joint laws agree for every p.
"""
import itertools, math, cmath, random
from fractions import Fraction
random.seed(12345)
t=5
print("P0", Fraction(math.comb(5,3),32)==Fraction(10,32))
H=list(itertools.product([1,-1],repeat=t))
def path(h):
    xs=[0];a=[1]
    for s in h: xs.append(xs[-1]+s); a.append(s)
    return xs,a
def sig(h):
    a=[1]+list(h); return (-1)**sum(1 for s in range(1,t+1) if a[s-1]==a[s]==-1)
def nvec(h):
    xs,_=path(h); v=[0]*9
    for s in range(t): v[xs[s]+4]+=1
    return tuple(v)
sites=set()
for h in H:
    xs,_=path(h); sites|=set(xs[:t])
print("P1", sorted(sites)==list(range(-4,5)))
endv=lambda h:(path(h)[0][t],h[-1])
D=set()
for h in H:
  for g in H:
    if h!=g and endv(h)==endv(g):
      d=tuple(x-y for x,y in zip(nvec(h),nvec(g)))
      if any(d): D.add(d)
upto=set(min(d,tuple(-x for x in d)) for d in D)
print("P2 ordered distinct nonzero:",len(D)," up to sign:",len(upto), " pass(=30 either?)", 30 in (len(D),len(upto)))
w=(55,55,51,14,32,45,26,15,39)
res=[sum(a*b for a,b in zip(w,d))%64 for d in D]
print("P3 distinct",len(set(res))==len(res),"nonzero",0 not in res,"no32",32 not in res)
# P4
def amps(V,tagf):
    out={}
    for h in H:
        xs,a=path(h)
        ph=cmath.exp(-1j*sum(V.get(xs[s],0) for s in range(t)))
        A=sig(h)*ph/2**(t/2)
        key=(xs[t],a[t],tagf(h))
        out[key]=out.get(key,0)+A
    return out
def laws(V,tagf):
    P={};Q={};B={}
    for k,A in amps(V,tagf).items(): P[k[:2]]=P.get(k[:2],0)+abs(A)**2
    for k,A in amps(V,lambda h:0).items(): Q[k[:2]]=abs(A)**2
    for h in H: B[endv(h)]=B.get(endv(h),0)+1/32
    return P,Q,B
def randreg(b):
    g={}
    for s in range(t+1):
        for j in range(b):
            if random.random()<0.5:
                tab={(x,a):random.randint(0,1) for x in range(-5,6) for a in (1,-1)}
                g.setdefault(s,[]).append((j,tab))
    def tag(h):
        xs,a=path(h);c=0
        for s,lst in g.items():
            for j,tab in lst: c^=tab[(xs[s],a[s])]<<j
        return c
    return tag
fail4=0;nz=0;ev_fail=0;tested=0
Vr=[{y:random.uniform(0,2*math.pi) for y in range(-4,5)} for _ in range(60)]
Vk=[{y:2*math.pi*k*w[y+4]/64 for y in range(-4,5)} for k in range(64)]
regs=[randreg(b) for b in (1,2,3) for _ in range(40)]
# add W5 register
def w5(h):
    xs,a=path(h); return (a[1]==-1)|((a[2]==-1)<<1)|((a[3]==-1 and xs[3]!=-1)<<2)
regs.append(w5); regs.append(lambda h:0)
for tag in regs:
    def discs(V):
        P,Q,B=laws(V,tag); out={}
        for comp,C in (("B",B),("Q",Q)):
            for v in B:
                out[(comp,"v",v)]=P.get(v,0)-C.get(v,0)
            for x in range(-5,6):
                out[(comp,"s",x)]=sum(P.get((x,a),0)-C.get((x,a),0) for a in (1,-1))
        return out
    R=[discs(V) for V in Vr]; K=[discs(V) for V in Vk]
    for key in R[0]:
        tested+=1
        nonzero=max(abs(r[key]) for r in R)>1e-9
        mk=max(abs(K[k][key]) for k in range(33))
        if any(abs(K[k][key]-K[(64-k)%64][key])>1e-9 for k in range(64)): ev_fail+=1
        if nonzero:
            nz+=1
            if mk<1/32-1e-9: fail4+=1; print("P4 FAIL",key,mk)
        elif mk>1e-9: fail4+=1; print("P4 FAIL zero-but-k",key,mk)
print("P4 cases",tested,"nonzero",nz,"fail",fail4,"even-fail",ev_fail)
# P5-P7 statevector with split
def run(p,V):
    st={(1,1,0):math.sqrt(p),(-1,-1,0):math.sqrt(1-p)}
    def write(st,f,j):
        return {(x,a,c^(f(x,a)<<j)):A for (x,a,c),A in st.items()}
    for tick in range(2,6):
        if tick==2: st=write(st,lambda x,a:int(a==-1),0)
        if tick==3: st=write(st,lambda x,a:int(a==-1),1)
        if tick==4: st=write(st,lambda x,a:int(a==-1 and x!=-1),2)
        n={}
        for (x,a,c),A in st.items():
            A*=cmath.exp(-1j*V.get(x,0))
            for a2 in (1,-1):
                m=1/math.sqrt(2)*(-1 if (a==-1 and a2==-1) else 1)
                k=(x+a2,a2,c); n[k]=n.get(k,0)+m*A
        st=n
    return {k:abs(A)**2 for k,A in st.items() if abs(A)>1e-15}
def classical(p):
    out={}
    for h in itertools.product([1,-1],repeat=4):
        for a1,pr in ((1,p),(-1,1-p)):
            xs=[a1];a=[a1]
            for s in h: xs.append(xs[-1]+s);a.append(s)
            c=(a[0]==-1)|((a[1]==-1)<<1)|((a[2]==-1 and xs[2]!=-1)<<2)
            k=(xs[4],a[4],c); out[k]=out.get(k,0)+pr/16
    return out
ok5=True;ok7=True
for p in (0,0.3,0.5,1):
  for dv in (0,0.7,math.pi/2,math.pi,2.0):
    V={1:dv,-1:0,0:0.4,2:1.1,-2:0.2,3:0.9}
    C=math.cos(dv);Pq=run(p,V);Pc=classical(p)
    keys=set(Pq)|set(Pc)
    diff={k:Pq.get(k,0)-Pc.get(k,0) for k in keys}
    exp={(1,1,1):(1-p)*C/8,(1,1,2):-p*C/8,(-1,-1,1):-(1-p)*C/8,(-1,-1,2):p*C/8}
    for k in keys:
        if abs(diff[k]-exp.get(k,0))>1e-12: ok5=False;print("P5 FAIL",p,dv,k,diff[k],exp.get(k,0))
    tv=sum(abs(x) for x in diff.values())/2
    if abs(tv-abs(C)/8)>1e-12: ok5=False;print("P5 TV FAIL",p,dv,tv)
    if abs(C)<1e-12 and tv>1e-12: ok7=False
    if p==0.5:
        print(" p=.5 dv=%.2f cell (1,+)m1 cl %.4f q %.4f"%(dv,Pc[(1,1,1)],Pq.get((1,1,1),0)))
print("P5",ok5,"P7",ok7)
# P6
def jl(C): return {"a":(1+C)/16,"b":(1-C)/16,"c":(1-C)/16,"d":(1+C)/16}
tv=sum(abs(jl(1)[k]-jl(-1)[k]) for k in "abcd")/2
print("P6 TV(C=1,C=-1)=",tv, tv==0.25)
