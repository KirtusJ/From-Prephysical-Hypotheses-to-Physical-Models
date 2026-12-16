"""Hidden flux in a single root direction. All visible vectors are doubled.
First check explicit witnesses and lower bounds, then regenerate the witnesses.
The optional full angle calculation uses U4I's local symbol criterion.
"""
import math
import sys
from pathlib import Path
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"checks"))
from u4i import (mats, determinant, principal, dot, need, formal, payload, matrix, e8_twice,
                 euler, obstructions, joint, sorted_lines, prepare, all_grams)

HARD=(6,6,30,30,-3,-11,2,3,3,1,1)



def records():
    raw=(root/"catalogue/Obstructions.tsv").read_text(encoding="utf8").splitlines()
    last=0
    for row in raw[1:]:
        a=tuple(map(int,row.split("\t")))
        need(len(a)==30,"input")
        i,n,t=a[0],a[1],a[2:13]
        z=(a[13:17],a[17:21],a[21:25])
        choice=(a[25:28],a[28],(a[29],))
        if i!=last:
            if last:yield old
            need(i==last+1, "index")
            old=(n,t,z,[choice])
        else:
            need(old[:3]==(n,t,z),"row order")
            old[-1].append(choice)
        last=i
    if last:yield old



def minor_data(A,z,angles):
    """Symmetric integer elimination with no permutations except skipping a zero direction."""
    i,j,k = angles
    pairs = ((2,i,j),(i,2,k),(j,k,2))
    M = [list(s)+[w[t] for w in z] for t,s in enumerate(A)]
    M.extend([list(w[:3])+list(b) for w,b in zip(z,pairs)])
    d=[1]
    for i in range(6):
        p=M[i][i]
        if p<0 or (not p and any(M[i][i:])):return None
        if not p:continue
        old=d[-1]
        for j in range(i+1,6):
            for k in range(i+1,6):
                f=M[j][k]*p-M[i][k]*M[j][i]
                need(f%old==0, "divisibility")
                M[j][k]=f//old
        d.append(p)
    return d


@lru_cache(None)
def candidates(t):
    G = mats(t[:7])
    heights = [math.isqrt(r//2) for r in t[:3]]
    h=t[7:]
    result=[]
    for s in product(*(range(-b,b+1) for b in heights)):
        if s <= (0,0,0):
            continue
        v,r = divmod(-dot(h[:3],s),h[3])
        if r or (sum(s)+v)%2 or v*v*2>t[3]:
            continue
        w=s+(v,)
        A=tuple(tuple(G[i][j]-2*w[i]*w[j] for j in range(3)) for i in range(3))
        if all(determinant(principal(A,p))>=0 for p in ((0,1),(1,2),(0,2),(0,1,2))):
            result.append((dot(w,w),max(map(abs,w)),w,A))
    return sorted(result)

def repair(t,z,a):
    for norm,height,w,A in candidates(t):
        for angles,_,_ in a:
            d=minor_data(A,z,angles)
            if d and (len(d)<7 or not obstructions(d)):
                return norm,height,w,angles,d
    raise ArithmeticError("no admissible lift")



def orbit_nodes(k):
    """Return the three signed edges of a forest, or raise for dependent roots."""
    a,b,c=k
    if a*b*c:
        need(a*b*c>0, "dependent")
        return ((0,1,1,1), (0,a,2,1), (0,b,3,1))
    if abs(a)+abs(b)+abs(c)==0:
        return ((0,1,1,1), (2,1,3,1), (4,1,5,1))
    K=((0,a,b),(a,0,c),(b,c,0))
    i=max(range(3),key=lambda j:sum(map(abs,K[j])))
    j,l=sorted((t for t in range(3) if t!=i),key=lambda t:-abs(K[i][t]))
    E=[None]*3
    E[i]=(0,1,1,1)
    E[j]=(0,K[i][j],2,1)
    E[l]=(1,K[i][l],3,1) if K[i][l] else (3,1,4,1)
    return tuple(E)


def roots(k):
    return tuple(tuple(a*(u==i)+b*(u==j) for u in range(8)) for i,a,j,b in orbit_nodes(k))


@lru_cache(maxsize=100)
def column_options(n,k,degrees,half):
    """X=2*visible flux. Coordinates in each tree component have one free value."""
    limit=math.isqrt(4*n)
    answer=[]
    edges=orbit_nodes(k)
    for parity in (0,1):
        if half and parity:continue
        start=-limit+((limit+parity)%2)
        partial=[(0,(0,)*8)]
        done=set()
        components=[]
        for i in range(8):
            if i in done:continue
            opts=[]
            for x in range(start,limit+1,2):
                row=[0]*8
                row[i]=x
                nodes={i}
                while True:
                    prev=len(nodes)
                    for (p,a,q,b),z in zip(edges,degrees):
                        if p in nodes and q not in nodes:
                            row[q]=(2*z-a*row[p])*b;nodes.add(q)
                        if q in nodes and p not in nodes:
                            row[p]=(2*z-b*row[q])*a;nodes.add(p)
                    if len(nodes)==prev:break
                sq=dot(row,row)
                if sq<=4*n:opts.append((sq,tuple(row)))
            done.update(nodes)
            components.append(opts)
        need(len(components)==5, "forest")
        for idx,opts in enumerate(components):
            partial=[(d+e,tuple(a+b for a,b in zip(u,v))) for d,u in partial for e,v in opts
                     if d+e<=4*n and (idx<4 or d+e==4*n)]
        for _,v in partial:
            if e8_twice(v) and (not half or e8_twice(tuple(x//2 for x in v))):
                answer.append(v)
    return tuple(sorted(answer))


def construct(t,Z,w,k):
    g=mats(t[:7])
    V=[[g[i][j]-2*w[i]*w[j] for j in range(4)] for i in range(4)]
    h=t[7:]
    need(h[2:]==(1,1) and h[0]%2==1,"ray")
    a,b,c=(column_options(V[i][i],k,tuple(row[i] for row in Z),
                          i==1 and h[i]%2==0) for i in range(3))
    for x in a:
        pool=[u for u in c if dot(x,u)==4*V[0][2]]
        if not pool:continue
        for y in b:
            if dot(x,y)!=4*V[0][1]:continue
            for v in pool:
                if dot(y,v)==4*V[1][2]:
                    final=tuple(-dot(u,h[:3]) for u in zip(x,y,v))
                    return x,y,v,final
    raise ArithmeticError((t,Z,w,k,len(a),len(b),len(c)))


def low_cost(t,z,a):
    need(t==HARD,"special Gram")
    out=[]
    for angles,D,primes in a:
        M=matrix(t[:7],z,angles)
        need(D==determinant(M)>0,"original")
        # The first restriction omits V3. The second uses all six columns.
        for indices,delta in [((0,1,3,4,5),(1,-1,0,0,0)),
                              (tuple(range(6)),(0,0,1,0,0,0))]:
            B=principal(M,indices)
            def sub(q):
                return determinant([[x-q*u*v for x,v in zip(row,delta)] for row,u in zip(B,delta)])
            m=sub(0)
            d=sub(2)
            need(m>0>d and sub(4)==2*d-m,"hidden component test")
            out.append(d)
    return tuple(out)+(0,)*(4-len(out))


def inspect(t,z,a,k,w,R,X):
    G=mats(t[:7])
    h=t[7:]
    need(all(len(r)==8 and e8_twice(tuple(2*x for x in r)) and dot(r,r)==2 for r in R),
         "three visible roots")
    need(all(e8_twice(x) for x in X) and all(len(x)==8 for x in X),"doubled visible")
    need(k in [s for s,_,_ in a] and k==tuple(dot(r,s) for r,s in combinations(R,2)),
         "inner products")
    need(z==tuple(tuple(dot(r,x)//2 for x in X) for r in R)
         and all(dot(r,x)%2==0 for r in R for x in X),"marking")
    need(all(euler(y)==12 for y in z) and len(set(z))==3, "indices")
    need(all(dot(x,y)+8*w[i]*w[j]==4*G[i][j]
             for i,x in enumerate(X) for j,y in enumerate(X)), "total Gram")
    need(not dot(w,h) and all(dot(u,h)==0 for u in zip(*X)), "ray")
    need(min(h)>0 and 2*max(h)<sum(h) and sum(w)%2==0, "common interior and parity")
    S=tuple(map(sum,zip(*X)))
    need(all(q%2==0 for q in S) and e8_twice(tuple(q//2 for q in S)), "visible half sum")
    c=tuple(-4*sum(w[j]*w[k] for j,k in combinations(range(4),2) if i not in (j,k))
            for i in range(4))
    norm=dot(w,w)
    need(norm==(6 if t==HARD else 2),"size")
    need(-6*euler(w)==dot(w,[b-12 for b in c])==0,"hidden slope compatibility")
    # All selected visible fluxes still span dimension three.
    need(determinant([[dot(x,y) for y in X[:3]] for x in X[:3]])>0, "visible rank")
    if t==HARD:
        need(abs(w[0]+w[1])==1 and sorted(w[:2])==[0,1]
             and sorted(w[2:])==[-2,-1], "sharp case")
        need(sum(c[:2])==-4 and sum(c[2:])==12,"sharp pairing")
        tail=low_cost(t,z,a)
    else:
        need(sorted(w)==[-1,0,0,1] and sorted(c)==[0,0,4,4],"smaller pairing")
        tail=(0,0,0,0)
    return norm,*c,*tail


def columns():
    out=["case","gram","rs","rt","st"]+["w"+str(j) for j in range(1,5)]
    return out+[k+str(i) for k in ("R","S","T","2V1_","2V2_","2V3_","2V4_") for i in range(1,9)]


def pack(i,n,k,w,R,X):
    return (i,n,*k,*w,*(a for r in (*R,*X) for a in r))


def unpack(line):
    x=tuple(map(int,line.split('\t')))
    need(len(x)==65,"table width")
    return x[:2],x[2:5],x[5:9],tuple(x[i:i+8] for i in range(9,33,8)),tuple(
        x[i:i+8] for i in range(33,65,8))


def generate():
    yield "\t".join(columns())
    for i,(n,t,z,a) in enumerate(records(),1):
        _,_,w,k,_=repair(t,z,a)
        X=construct(t,z,w,k)
        yield "\t".join(map(str,pack(i,n,k,w,roots(k),X)))


def guest_tuple(i,n,t,z,a,k,w,R,X):
    # Both obstructed angle choices are retained for the lower bound.
    aa=[e[0] for e in a]+[(-9,)*3]
    row=(*pack(i,n,k,w,R,X),*t,*(v for y in z for v in y),*aa[0],*aa[1])
    need(len(row)==94 and len(a)<=2,"C input")
    return row


def c_table(inputs,table):
    return "".join("  {"+",".join(map(str,guest_tuple(i,n,t,z,a,*unpack(line)[1:])))+"},\n"
                   for i,((n,t,z,a),line) in enumerate(zip(inputs,table[1:],strict=True),1))


def run():
    table=(root/"catalogue/HiddenFlux.tsv").read_text(encoding="utf8").splitlines()
    need(table[0].split("\t")==columns(),"header")
    inputs=list(records())
    need(len(inputs)==124 and len(table)==125, "scope")
    rows=[]
    for i,((n,t,z,a),line) in enumerate(zip(inputs,table[1:],strict=True),1):
        ids,k,w,R,X=unpack(line)
        need(ids==(i,n),"case")
        rows.append((i,*inspect(t,z,a,k,w,R,X)))
    need(Counter(row[1] for row in rows)=={2:110,6:14},"exhaustion")
    need(sum(len(a) for _,t,_,a in inputs if t==HARD)==18,"all angle choices")
    need(table==list(generate()),"regeneration")
    c_source=(root/"guest/U4J_Hidden.c").read_text(encoding="utf8")
    given=c_source.split("static const I sample[][94] = {\n")[1].split("};")[0]
    need(given==c_table(inputs,table),"guest input")
    need(rows==[tuple(map(int,w.split())) for w in payload("U4J_Hidden")],"guest review")
    names=formal("FluxShare","U4J")
    need(names==("hidden_even saturated_turn threetoone projected_cap zero_norm lower_norms "
                 "contraction weighted_floor fraction_value pair_share share_order root_example "
                 "hidden_class shifted_constraints").split(),"Lean review")
    print("PASS U4J. 124 explicit lifts, 14 sharp cases, 36 negative minors, 14 Lean records.")


def all_angles():
    # Allows each angle choice to have its own completion.
    stats=Counter()
    for g in all_grams():
        t=prepare(g)
        for z,st in joint(g,[v for v in sorted_lines(g) if euler(v)==12]):
            if not st:
                continue
            for item in st:
                if item[2]:
                    norm,_,w,k,d=repair(t,z,[item])
                    need(not dot(t[7:],w) and sum(w)%2==0,"shifted")
                    stats[norm]+=1
    need(stats=={2:4594,4:132,6:103,10:32},"angles")
    print("PASS all 4,861 fixed angle failures admit a one-direction lift.")


if __name__=="__main__":
    need(sys.argv[1:] in ([],["--angles"]), "unknown switch")
    run()
    if len(sys.argv)>1:
        all_angles()
