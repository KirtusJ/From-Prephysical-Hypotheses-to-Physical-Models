"""Micro-review checks (predicates in notes.txt, fixed before run). seed=20261205. Refuses to overwrite result."""
import itertools, random, cmath, math, os, sys, json
from collections import defaultdict
OUT=sys.argv[1]
if os.path.exists(OUT): sys.exit("refuse overwrite")
R=random.Random(20261205); res={}
def hists(t): return list(itertools.product([1,-1],repeat=t))
def path(h):
    xs=[0];a=[1]
    for s in h: xs.append(xs[-1]+s); a.append(s)
    return xs,a
def sigma(h):
    a=(1,)+h; return (-1)**sum(1 for s in range(1,len(a)) if a[s-1]==a[s]==-1)
def visits(h):
    xs,_=path(h); n=defaultdict(int)
    for s in range(len(h)): n[xs[s]]+=1
    return n
def amp(h,V):
    xs,_=path(h); z=1
    for s in range(len(h)): z*=cmath.exp(-1j*V.get(xs[s],0))
    return 2**(-len(h)/2)*sigma(h)*z
# C0
H4=[h for h in hists(4) if sum(h)==0]
res['C0']=dict(n_site0=len(H4),n_sigma_minus=sum(1 for h in H4 if sigma(h)==-1),minus=[''.join('R' if s>0 else 'L' for s in h) for h in H4 if sigma(h)==-1])
# permutation register: perm[(s,x,a)] list
def rand_perm_reg(t,b,pid):
    P={}
    for s in range(t+1):
        for x in range(-s,s+1):
            for a in (1,-1):
                p=list(range(2**b))
                if R.random()>pid: R.shuffle(p)
                P[(s,x,a)]=p
    return P
def xor_reg(t,b,pid):
    P={}
    for s in range(t+1):
        for x in range(-s,s+1):
            for a in (1,-1):
                m=0 if R.random()<pid else R.randrange(2**b)
                P[(s,x,a)]=[c^m for c in range(2**b)]
    return P
def tag(h,P,upto=None):
    xs,a=path(h); c=0
    for s in range(len(h)+1 if upto is None else upto+1): c=P[(s,xs[s],a[s])][c]
    return c
# A1 direct simulation
def direct(t,b,P,V):
    st=defaultdict(complex); st[(0,1,P[(0,0,1)][0])]=1
    for s in range(1,t+1):
        new=defaultdict(complex)
        for (x,a,c),v in st.items():
            v*=cmath.exp(-1j*V.get(x,0))
            for a2 in (1,-1):
                coef=(1 if (a==1 or a2==1) else -1)/math.sqrt(2)
                new[(x+a2,a2,c)]+=coef*v
        st=defaultdict(complex)
        for (x,a,c),v in new.items(): st[(x,a,P[(s,x,a)][c])]+=v
    return {k:abs(v)**2 for k,v in st.items()}
def tagformula(t,P,V):
    S=defaultdict(complex)
    for h in hists(t):
        xs,a=path(h); S[(xs[-1],a[-1],tag(h,P))]+=amp(h,V)
    return {k:abs(v)**2 for k,v in S.items()}
err=0
for trial in range(20):
    t=R.choice([4,5,6]);b=R.choice([2,3]);P=rand_perm_reg(t,b,0.3)
    V={y:R.uniform(0,2*math.pi) for y in range(-t,t+1)}
    d1=direct(t,b,P,V);d2=tagformula(t,P,V)
    err=max(err,max(abs(d1.get(k,0)-d2.get(k,0)) for k in set(d1)|set(d2)))
res['A1_maxerr']=err; res['A1']='PASS' if err<1e-12 else 'FAIL'
# A2
ok=True;okp=True
for trial in range(50):
    P=rand_perm_reg(7,3,R.choice([0.,0.5,0.8]))
    part={}
    for end in [(1,1),(-1,-1)]:
        cl=defaultdict(set)
        for h in hists(7):
            xs,a=path(h)
            if (xs[-1],a[-1])==end: cl[tag(h,P)].add(h[:6])
        part[end]=sorted(sorted(v) for v in cl.values())
    ok&=part[(1,1)]==part[(-1,-1)]
    by=defaultdict(list)
    for h in hists(7):
        xs,a=path(h); by[(xs[-1],a[-1])].append(h)
    for end,hs in by.items():
        for h,g in itertools.combinations(hs,2):
            okp&=((tag(h,P)==tag(g,P))==(tag(h,P,6)==tag(g,P,6)))
res['A2']=dict(same_partition=ok,prefix_label=okp)
# A3 thm:own search
def own_test(t,P):
    by=defaultdict(list)
    for h in hists(t):
        xs,a=path(h); by[(xs[-1],a[-1])].append(h)
    nonconst=any(len({tag(h,P) for h in hs})>1 for hs in by.values())
    coef=defaultdict(int)
    for end,hs in by.items():
        for h in hs:
            for g in hs:
                if tag(h,P)!=tag(g,P):
                    nh,ng=visits(h),visits(g)
                    d=tuple(sorted((y,nh[y]-ng[y]) for y in set(nh)|set(ng) if nh[y]!=ng[y]))
                    coef[(end[0],d)]+=sigma(h)*sigma(g)
    zero=all(v==0 for v in coef.values())
    return nonconst,zero
found={'perm':[], 'xor':[]}; ntested={'perm':0,'xor':0}
for kind,gen in (('perm',rand_perm_reg),('xor',xor_reg)):
    for trial in range(3000):
        t=R.choice([4,5]);b=2;P=gen(t,b,R.choice([0.85,0.92,0.97]))
        nc,z=own_test(t,P); ntested[kind]+=nc
        if nc and z and len(found[kind])<2:
            by=defaultdict(dict)
            for h in hists(t):
                xs,a=path(h); by[str((xs[-1],a[-1]))][''.join('R' if s>0 else 'L' for s in h)]=tag(h,P)
            found[kind].append(dict(t=t,tags={k:v for k,v in by.items() if len(set(v.values()))>1}))
res['A3']=dict(nonconst_tested=ntested,counterexamples=found)
# A4
brk=0;n=0
for trial in range(2000):
    P=rand_perm_reg(5,2,0.5)
    T=lambda w:tag(tuple(1 if ch=='R' else -1 for ch in w),P)
    m1=T('RLRLR')==T('RLLRR'); m2=T('LRRLR')==T('LRLRR'); n+=1; brk+=(m1!=m2)
    Q=xor_reg(5,2,0.5); T2=lambda w:tag(tuple(1 if ch=='R' else -1 for ch in w),Q)
    assert (T2('RLRLR')==T2('RLLRR'))==(T2('LRRLR')==T2('LRLRR'))
res['A4']=dict(perm_breaks=brk,of=n,xor_breaks=0)
# B1 flux(c)
def nodes(t): return [(s,x) for s in range(t+1) for x in range(-s,s+1,2)]
Bres=[]
for t in (5,6):
  for trial in range(10):
    b=2; G={(s,x,a):R.randrange(4) for s in range(t+1) for x in range(-s,s+1) for a in (1,-1)}
    P={k:[c^v for c in range(4)] for k,v in G.items()}
    V={y:R.uniform(0,2*math.pi) for y in range(-t,t+1)}
    law=defaultdict(float)
    for (x,a,c),p in tagformula(t,P,V).items(): law[(x,a)]+=p
    avg=defaultdict(float); maxgauge=0
    for chi in range(4):
        def ge(s,x,a): return bin(chi&G[(s,x,a)]).count('1')%2   # chi.g on edge = vertex (s,x,a), s>=1
        def walk(gfun):
            S=defaultdict(complex)
            for h in hists(t):
                xs,aa=path(h); sg=sum(gfun(s,xs[s],aa[s]) for s in range(1,t+1))
                S[(xs[-1],aa[-1])]+=amp(h,V)*(-1)**sg
            return S
        phi={nd:R.randrange(2) for nd in nodes(t)}; last={x:R.randrange(2) for x in range(-t-1,t+2)}
        def g2(s,x,a):
            v=ge(s,x,a)+phi[(s-1,x-a)]+phi[(s,x)]
            if s==t: v+=last[(x,a)] if False else last[x*2+(a>0)] if (x*2+(a>0)) in last else 0
            return v%2
        last={x*2+(a>0):R.randrange(2) for x in range(-t,t+1) for a in (1,-1)}
        S1=walk(ge);S2=walk(g2)
        for k in S1:
            avg[k]+=abs(S1[k])**2/4
            if abs(S1[k])>1e-9:
                r=S2[k]/S1[k]; maxgauge=max(maxgauge,min(abs(r-1),abs(r+1)))
    e=max(abs(law[k]-avg[k]) for k in set(law)|set(avg))
    Bres.append((t,e,maxgauge))
res['B1']=dict(max_law_err=max(x[1] for x in Bres),max_gauge_dev=max(x[2] for x in Bres),runs=len(Bres))
json.dump(res,open(OUT,'x'),indent=1,default=str); print(json.dumps(res,default=str)[:3000])
