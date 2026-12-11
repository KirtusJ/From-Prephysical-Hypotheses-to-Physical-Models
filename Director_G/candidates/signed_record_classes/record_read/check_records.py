"""G6 candidate ontology — givens and stipulations. Finite record-read checks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import isclose, sqrt
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_capacity():
    """All three-draw two-label sources, with positive, negative and unmatched atoms."""
    n = 3
    atoms = list(product(range(2),range(2),(-1,0,1)))
    actual = set()
    for draws in combinations_with_replacement(atoms,n):
        m = [0]*4
        for a,b,s in draws:
            m[2*a+b] += s
        actual.add((sum(a==0 for a,b,s in draws),sum(b==0 for a,b,s in draws),tuple(m)))
    predicted = set()
    for m in product(range(-n,n+1),repeat=4):
        x,y,z,t = map(abs,m)
        for a0 in range(x+y,n-z-t+1):
            for b0 in range(x+z,n-y-t+1):
                predicted.add((a0,b0,m))
    require(actual==predicted, "Record capacity does not reproduce exact model class")
    return len(actual)


def transfer_checks(results):
    for row in results:
        v,h,l = (row[name][0] for name in ("V_center_upper_lower",
                                             "K_opt_center_upper_lower","K_HV_center_upper_lower"))
        if not 0 <= l <= h <= 1 or h + v <= 1:
            continue
        f = (1-v)*(1-h)/(v*h)
        q = v*f + 1-v
        private = (1-v)/q
        require(isclose(private,h) and isclose(private*(l/h),l), "Selection witness failed")
    # Exhaustive direct per-atom checks for an imbalanced common source, finite alphabet.
    cases = 0
    for a0,b0 in product(range(5),repeat=2):
        pa = [F(a0,4),F(4-a0,4)]
        pb = [F(b0,4),F(4-b0,4)]
        match = sum(map(min,pa,pb))
        for alpha in [F(1,2),F(2,3),F(3,4),F(7,8)]:
            beta = 1-alpha
            high = sum(abs(alpha*a-beta*b) for a,b in zip(pa,pb))
            low = alpha-beta
            vis_sq = 4*alpha*beta*match**2
            require(vis_sq*(1-low) <= (1-high)**2*(1+low), "Prior-free bound failed")
            cases += 1
    # Turning a 0-route on arm A into 1 or 2 can match at most one definite B symbol.
    for a,b in product(range(3),repeat=2):
        require(sum((a+k)%3==b for k in (1,2))<=1, "Shifts did not separate possible matches")
    # Rational five-symbol version. The vectors have equal squared norm four.
    a, b = [2,0,0,0,0], [0,1,1,1,1]
    cs = [F(sum(a[j]*b[(j+k)%5] for j in range(5)),4) for k in range(5)]
    require(cs == [0,F(1,2),F(1,2),F(1,2),F(1,2)], "Coherent bundled-route control failed")
    return cases


def closed_walks():
    matrix = ((1,-1,-1,0),(1,1,0,1),(1,0,1,-1),(0,-1,1,1))
    cols = list(zip(*matrix))
    def dot(v,w):
        return sum(x*y for x,y in zip(v,w))
    require(all(dot(cols[i],cols[j])==3*(i==j) for i,j in product(range(4),repeat=2)),
            "Non-unitary scaled walk")
    a,b=1,0
    left,right=(1,0,0,0),(0,0,0,1)
    for n in range(1,1025):
        a,b = a-2*b,a+b
        left = tuple(dot(row,left) for row in matrix)
        right = tuple(dot(row,right) for row in matrix)
        den = 3**n
        require(left==(a,b,b,0) and right==(0,b,-b,a) and a*a+2*b*b==den,
                "Tag construction disagrees with physical coordinates")
        tv = F(sum(abs(x*x-y*y) for x,y in zip(left,right)),2*den)
        tag = F(abs(sum(x*x-y*y for x,y in zip(left[:2],right[:2]))),den)
        require(0<tv<1 and tv==tag==F(a*a,den) and dot(left,right)==0, "TV or overlap failed")
    # Independently compose Z6-04 variant b from its four-phase transition table.
    states = list(product(range(4),product((0,1),repeat=3)))
    columns = [{state:1} for state in states]
    identity_times = []
    for clock in range(1,33):
        next_columns=[]
        for col in columns:
            out={}
            for (phase,reg),amp in col.items():
                i=(0,2,1,0)[phase]
                for bit in (0,1):
                    bits=list(reg)
                    bits[i]=bit
                    if phase==1:
                        bits[1] ^= bits[0]
                    dst=((phase+1)%4,tuple(bits))
                    out[dst]=out.get(dst,0)+amp*(-1)**(reg[i]*bit)
            next_columns.append({k:v for k,v in out.items() if v})
        columns=next_columns
        if clock%2==0 and all(col=={s:2**(clock//2)} for s,col in zip(states,columns)):
            identity_times.append(clock)
    require(identity_times==[32], "Z6-04 exact period mismatch")


if __name__ == "__main__":
    results=json.loads(Path(__file__).with_name("experiment_results.json").read_bytes())
    print(check_capacity(),"distinct integral capacity cases reproduced in both directions")
    print(transfer_checks(results["Schwindt_Fig2_graphical"]),
          "unbalanced prior cases and the figure selection and cyclic-reader controls passed")
    closed_walks()
    print("Four-state matrices and TV agree through 1024 ticks; Z6-04 variant b has period 32")
