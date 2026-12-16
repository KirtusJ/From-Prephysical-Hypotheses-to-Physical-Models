"""U85. Representation invariants and matched character moments."""
from pathlib import Path
from math import comb,factorial
from hashlib import sha256
from collections import Counter
from itertools import combinations,combinations_with_replacement
import runpy
import json
import re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
base=runpy.run_path(str(HERE.parent/"U84"/"verify.py"))
w=base["w"]
need,dot,W,proj=map(base.get,("need","dot","PROJ","wv"))
R=(61953,32741,17331)
DEFECT=[0,-76609255680,0,267377436000,-61196420160,0,-165820296960,0,
        -242439104160,-34157648160,268097597280,401535403200,-202975087680]


def det(x,y,z):
    a,b,c=x
    d,e,f=y
    g,h,i=z
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def invariants():
    _,known,results=base["experiment"]()
    # The coefficient vector orthogonal to both fourth-order directions.
    diag=(0,-666,654)
    f=tuple(x//2-3300*y for x,y in zip(proj(known[120]),diag))
    need(f==(-39600,-156600,437400),"fundamental")
    need(dot(R,f)==dot(R,W)==0 and -55*dot(R,diag)==575906760,"null relation")
    need(dot(R,diag)!=0,"commutator correction matters")
    equal=[]
    for B,m in sorted(known.items()):
        v=proj(m)
        equal.append([B,*v[:2]])
    need(det(*equal[:3])==-161719027200000,"rank of 5,10,24")
    seen=[]
    for p,b,m,z,ok in results:
        if not z:continue
        d=575906760*b+dot(R,proj(m))
        need((d==0)==ok,"complete comparison")
        seen.append(d)
    need(seen==DEFECT,"nine failures")
    print("Quartic projection residuals",seen)
    return results


def finite_moments():
    for r in range(1,26):
        coeff={j:(-1)**(r-j)*comb(2*r,r+j) for j in range(-r,r+1)}
        need(all(v==coeff[-k] for k,v in coeff.items()) and coeff[0]%2==0,"pairs")
        for n in range(2*r+1):
            need(sum(v*j**n for j,v in coeff.items())==(factorial(n) if n==2*r else 0),"moment")
    # Explicit witness for r=3. The kernel of wedge: Sym^2(exterior^2)->exterior^4
    # is SU(5)-invariant. Its weights are obtained by subtraction since wedge is onto.
    five=w["FIVE"]
    ten=[w["add"](a,b) for a,b in combinations(five,2)]
    s=Counter(w["add"](a,b) for a,b in combinations_with_replacement(ten,2))
    for p in five:s[w["sub"](w["ZERO"],p)]-=1
    Y=w["Y"]
    def charged(q):return tuple(6*q*x for x in Y)
    def swap(x):return x[:2]+(x[3],x[2],x[4])
    need(sum(s.values())==50 and min(s.values())>=0 and s[charged(2)]==1,"kernel")
    full=Counter({w["ZERO"]:20})
    for p,n in s.items():
        full[p]+=6*n
        full[w["sub"](w["ZERO"],p)]+=6*n
    twin=full.copy()
    for j in range(-3,4):twin[charged(j)]+=(-1)**(3-j)*comb(6,j+3)
    need(min(twin.values())>=0 and sum(twin.values())==sum(full.values())==620,"physical multiplicities")
    need(all(n==full[swap(p)] for p,n in full.items()),"symmetry")
    need(twin[charged(3)]==1 and twin[swap(charged(3))]==0,"transposition")
    need(all(full[x]==twin[x] for x in set(full)|set(twin) if x not in [charged(j) for j in range(-3,4)]),
         "spectator invariance")
    for n in range(7):
        def mom(bag):
            return sum(m*(dot(p,Y)//180)**n for p,m in bag.items() if p in [charged(j) for j in range(-3,4)])
        need(mom(twin)-mom(full)==(720 if n==6 else 0),"sixth moment")
    print("Orders 2 through 50 spot-checked. At order six, 620 Weyl components on each side, difference 720.")


def formal():
    p=ROOT/"lean/MatterMoments.lean"
    r=(ROOT/"lean/U85.json").read_bytes()
    data=json.loads(r)
    t=data["proofs"]["MatterMoments"]
    need(t["sha256"]==sha256(p.read_bytes()).hexdigest(),"Lean source pin")
    need(set(t["axioms"])=={"MatterMoments."+x for x in re.findall(r"^#print axioms (\w+)",p.read_text("utf8"),re.M)}
         and data["total"]==len(t["axioms"])==18,"Lean coverage")
    need(all(set(a)<={"propext","Quot.sound","Classical.choice"} for a in t["axioms"].values()),"axioms")
    need(sha256(r).hexdigest()=="8a1a9b8f390422c407589a7b5c1cc95f6f147da44cbd4072c13dda788c6e3937","archive")
    print("18 formal records checked.")


if __name__=="__main__":
    invariants()
    finite_moments()
    formal()
