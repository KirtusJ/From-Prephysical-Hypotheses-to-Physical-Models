"""G6 candidate ontology — givens and stipulations. Population checks on first records."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import isclose, log2, pi, sin, sqrt


def require(condition, message):
    if not condition:
        raise ValueError(message)


def record_panel(law, last):
    """Atoms are (A bin, B bin, A earlier within a tie bin); last+1 is overflow."""
    cells = {}
    for i,j in product(range(last+1),repeat=2):
        empty = a_wins = 0
        for (a,b,priority_a),mass in law.items():
            if a > i and b > j:
                empty += mass
            elif a <= i and (b > j or a < b or (a == b and priority_a)):
                a_wins += mass
        cells[i,j] = empty,a_wins,1-empty-a_wins
    return cells


def invert(cells, last):
    """Exact population criterion, including disabled settings in row/column 0."""
    cuts = range(last+1)
    require(set(cells) == set(product(cuts,repeat=2)), "Missing cutoff pair")
    for v in cells.values():
        require(len(v)==3 and min(v)>=0 and sum(v)==1, "Unnormalized population")
    require(cells[0,0] == (1,0,0), "Disabled inputs must give no event")
    empty = {key:v[0] for key,v in cells.items()}
    cumulative = {key:v[1] - empty[0,key[1]] + v[0] for key,v in cells.items()}
    require(all(cumulative[i,0] == cumulative[0,i] == 0 for i in cuts), "Inconsistent solo winner")
    law = {}
    for a,b in product(range(1,last+2),repeat=2):
        mass = (empty[a-1,b-1] - empty.get((a,b-1),0)
                - empty.get((a-1,b),0) + empty.get((a,b),0))
        require(mass>=0, "Negative joint time-bin mass")
        if max(a,b) > last:
            # The relative order of two overflow times is never observed.
            law[a,b,False] = mass
            continue
        aw = cumulative[a,b]-cumulative[a-1,b]-cumulative[a,b-1]+cumulative[a-1,b-1]
        require(0<=aw<=mass, "Negative or excessive ordered mass")
        if a != b:
            require(aw==(mass if a<b else 0), "Wrong strict bin order")
            law[a,b,False] = mass
        else:
            law[a,b,True] = aw
            law[a,b,False] = mass-aw
    require(record_panel(law,last)==cells, "Closing a gate changed an unrelated win")
    return {k:v for k,v in law.items() if v}


def must_fail(panel, last):
    try:
        invert(panel,last)
    except ValueError:
        return
    raise AssertionError("Incompatible population accepted")


def grids():
    last = 2
    atoms = [(a,b,False) for a,b in product(range(1,4),repeat=2)] + [(a,a,True) for a in (1,2)]
    seen=set()
    for sample in combinations_with_replacement(atoms,3):
        law={k:F(sample.count(k),3) for k in set(sample)}
        panel=record_panel(law,last)
        require(invert(panel,last)==law,"Joint masses or tie order failed to round-trip")
        seen.add(tuple(panel.values()))
    # Same empty rates in every cell, different priority for one cutoff choice.
    wrong = record_panel({(1,1,True):F(1)},last)
    wrong[1,2]=(0,0,1)
    must_fail(wrong,last)
    # All three individual rates look like probabilities but their intersection would be negative.
    wrong={(0,0):(1,0,0),(1,0):(F(3,4),F(1,4),0),(0,1):(F(3,4),0,F(1,4)),
           (1,1):(F(1,4),F(1,2),F(1,4))}
    must_fail(wrong,1)
    return len(seen)


def rival_times():
    def density(i,j,altered):
        bump = {(1,5):1,(1,6):-1,(2,5):-1,(2,6):1}
        return F(2+altered*bump.get((i,j),0),128)
    laws=[]
    for alt in (False,True):
        law={}
        for a,b in product(range(1,9),repeat=2):
            mass=density(a,b,alt)
            if a==b:
                law[a,b,False]=law[a,b,True]=mass/2
            else:
                law[a,b,False]=mass
        laws.append(record_panel(law,8))
    same,changed=laws
    for k in range(9):
        for key in ((k,k),(k,0),(0,k)):
            require(same[key]==changed[key],"Passive laws should coincide for the two rivals")
    require(same[1,5][0]==F(42,128) and changed[1,5][0]==F(43,128),"Unequal cut lost discriminator")


def rate_and_storage():
    # K(x) is the integrated hazard at squared amplitude x.
    def hazard(x):
        return x*(1+0.05*sin(2*pi*log2(x)))
    for x in [i/37 for i in range(1,101)]:
        require(isclose(hazard(x),2*hazard(x/2)), "Dyadic rival must pass the equal two-way split")
    require(abs(3*hazard(1/3)-hazard(1)) > 0.02, "Three-way split should reject this law")
    # Recompute 8 mW from the published supplemental table, including the vacuum.
    p01,p10,p11=1.185e-4,0.984e-4,5.18e-9
    p00=1-p01-p10-p11
    results = {}
    for edition,visibility in (("journal",0.969),("preprint",0.965)):
        p=p01+p10
        coherence=visibility*p/2
        concurrence=max(0,2*coherence-2*sqrt(p00*p11))
        selected_minor=min(p10,p01,coherence)
        selected_major=coherence**2/selected_minor
        require(selected_major<=max(p01,p10), "Infeasible measured one-excitation block")
        bound=selected_minor+selected_major
        gain=coherence/sqrt(p10*p01)
        high,low=[p*(1+sign*gain)/(1-p11) for sign in (1,-1)]
        require(0<=low<=high<=1, "Invalid flag-dependent retrieval")
        require(isclose((1-p11)*(high+low)/2,p)
                and isclose((1-p11)*(high-low)*sqrt(p10*p01)/(2*p),coherence),
                "Selective retrieval fails to reproduce the weighted block")
        results[edition]=(concurrence,bound,bound/p)
    require(6.53e-5<results["preprint"][0]<6.55e-5 and 6.62e-5<results["journal"][0]<6.63e-5,
            "Concurrence reconstruction")
    return 3*hazard(1/3),results


def detector_overlap():
    # Common shutter-stable local attempts; the two latches may suppress a second hit.
    for cells in combinations_with_replacement(range(4),4):
        pa=F(sum(x in (1,3) for x in cells),4)
        pb=F(sum(x in (2,3) for x in cells),4)
        both=F(cells.count(3),4)
        for report in (1,2,3):
            observed=[report if x==3 else x for x in cells]
            a=F(sum(x in (1,3) for x in observed),4)
            b=F(sum(x in (2,3) for x in observed),4)
            d=F(observed.count(3),4)
            require(pa-a+pb-b+d==both, "Local deficit and observed doubles do not account for overlap")
    # Guerreiro journal Table 1: each singles/triples probability has its own denominator.
    for label,na,ha,nb,hb,hab in (
            ("spacelike",94800,5570000,63800,5860000,17145000),
            ("timelike",99000,6130000,62200,6100000,18345000)):
        expected=hab*F(na,ha)*F(nb,hb)
        print(label,"expected independent triples",float(expected),"observed",4)


if __name__=="__main__":
    print(grids(),"two-cutoff panels reconstructed; inconsistent order and negative mass rejected")
    rival_times()
    print("Both simultaneous and solo panels equal; mismatched gates give 42/128 and 43/128 empty")
    split,versions=rate_and_storage()
    print("Three-way rival hazard",round(split,8),"8 mW (concurrence, coherent mass, sector fraction)",versions)
    detector_overlap()
