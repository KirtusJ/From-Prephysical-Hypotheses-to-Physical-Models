"""Exact outcome tables for a closed qubit bath and for two independent noisy channels."""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm
import numpy as np
import sympy as sp

from counts import BREAD, CREAD, NOMINAL, REGISTERED, UQ, directory, load, physical_rows

AXES = "xyz"
PAULI = (np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1]))
IDENTITY = np.eye(2,dtype=int)
ZERO = np.diag([1,0])
# Cayley parameter numerator, in (system,bath) bit order.
CAYLEY_NUMERATOR = (
    [[-51,-61,-15,-47],[-61,2,6,-5],[-15,6,-19,-128],[-47,-5,-128,68]],
    [[0,12,-25,1],[-12,0,-51,16],[25,51,0,78],[-1,-16,-78,0]])


def blocks(real, imag):
    return np.block([[real,-imag],[imag,real]])


def cayley(entries):
    real, imag = (sp.Matrix(x) for x in entries)
    h = real+sp.I*imag
    assert h == h.H
    unitary = ((256*sp.eye(4)-sp.I*h).inv()*(256*sp.eye(4)+sp.I*h)).applyfunc(sp.expand)
    parts = [unitary.applyfunc(part) for part in (sp.re,sp.im)]
    den = lcm(*(int(sp.denom(x)) for part in parts for x in part))
    scaled = [den*part for part in parts]
    assert all(x.is_Integer for part in scaled for x in part)
    gate = blocks(*(np.vectorize(int,otypes=[object])(np.array(part.tolist())) for part in scaled))
    assert np.array_equal(gate.T@gate,den**2*np.eye(8,dtype=object))
    return gate,den


def doubled_projector(axis, sign, bath):
    # Pauli entries here are exactly 0, +/-1, +/-i before conversion.
    mat = np.kron(IDENTITY+sign*PAULI[axis],bath)
    return blocks(mat.real.astype(int).astype(object),mat.imag.astype(int).astype(object))


def trace_system(matrix):
    # R(complex matrix) has coordinates (real/imaginary, system, bath).
    return matrix.reshape(2,2,2,2,2,2).trace(axis1=1,axis2=4).reshape(4,4)


def closed_law():
    u,den = cayley(CAYLEY_NUMERATOR)
    states,effects = {},{}
    for i,j,sa,sb in product(range(3),range(3),(1,-1),(1,-1)):
        a = doubled_projector(i,sa,ZERO)
        b = doubled_projector(j,sb,IDENTITY)
        states[i,j,sa,sb] = trace_system(b@u@a@u.T)
        prep = doubled_projector(i,sa,IDENTITY)
        effects[i,j,sa,sb] = trace_system(prep@u.T@b@u)
    def law(i,j,k,l,sa,sr,b,c):
        state = states[i,j,sa,(-1)**b]
        effect = effects[k,l,(-1)**b*sr,(-1)**c]
        # The real representation doubles a trace. Four doubled projectors
        # contribute 16, and the two gates contribute their squared denominators.
        return F(int(np.trace(state@effect)),32*den**4)
    return law


def rotation(q):
    # Quaternion (x,y,z,w) gives a rational 3-D rotation, independent of norm.
    vec = np.array(q[:3],dtype=object)
    x,y,z=vec
    w=q[3]
    norm = sum(n*n for n in q)
    cross = np.array([[0,-z,y],[z,0,-x],[-y,x,0]],dtype=object)
    mat = ((2*w*w-norm)*np.eye(3,dtype=object)+2*np.outer(vec,vec)+2*w*cross)*F(1,norm)
    assert np.array_equal(mat.T@mat,np.eye(3)) and norm>0
    return mat


def independent_law():
    channel = (9*rotation((4,-4,7,16))+7*rotation((-6,7,-3,16)))/16
    def law(i,j,k,l,sa,sr,b,c):
        return (1+(-1)**b*sa*channel[j,i])*(1+(-1)**(b+c)*sr*channel[l,k])/4
    return law


def check(law,rows):
    eta = F(REGISTERED,NOMINAL)
    least_ratio = None
    table = {}
    for (a,b,r,c), hist in rows.items():
        assert sum(hist)==REGISTERED
        args = tuple(AXES.index(s[0]) for s in (a,b,r,c))
        sa,sr = (1 if a[1]=="p" else -1),(1 if r[1]=="p" else -1)
        true = {(t,v):law(*args,sa,sr,t,v) for t,v in product(range(2),repeat=2)}
        assert sum(true.values())==1 and min(true.values())>=0
        registered = []
        complete = []
        for count,(rb,rc) in zip(hist,product(range(2),repeat=2)):
            prob = sum(BREAD[rb][t]*CREAD[rc][v]*x for (t,v),x in true.items())/10**6
            assert isinstance(prob,F) and prob>0
            observed = F(count,REGISTERED)
            keep = eta*observed/prob
            assert 0<=keep<=1
            registered.append(prob*keep)
            complete.append(prob)
            if count:
                item = (prob/observed,(a,b,r,c),str(rb)+str(rc))
                least_ratio = item if least_ratio is None else min(least_ratio,item)
        assert sum(complete)==1 and sum(registered)==eta
        assert [w/eta for w in registered] == [F(n,REGISTERED) for n in hist]
        table[a,b,r,c] = complete
    return least_ratio,table


def all_launch_test(closed, fresh):
    """Find a setting and a binary event that separate these two complete laws."""
    trials = []
    for setting, p in closed.items():
        q = fresh[setting]
        event = tuple(i for i in range(4) if p[i]>q[i])
        high = sum(p[i] for i in event)
        low = sum(q[i] for i in event)
        trials.append((high-low,setting,event,high,low))
    gap,setting,event,high,low = max(trials)
    print("Unfiltered comparison:",setting,"reported bins",[format(i,"02b") for i in event])
    print("Closed, independent, gap:",float(high),float(low),float(gap))
    # Choose a cutoff near the midpoint. Verify the operating error on the
    # fixed SIMPLE alternatives using exact binomial probabilities.
    for n in range(1,2001):
        cutoff = int(n*(low+high)/2)+1
        def probability(p, counts):
            return F(sum(comb(n,k)*p.numerator**k*(p.denominator-p.numerator)**(n-k)
                         for k in counts),p.denominator**n)
        false_closed = probability(low,range(cutoff,n+1))
        false_fresh = probability(high,range(cutoff))
        if max(false_closed,false_fresh) <= F(1,20):
            print("Independent unfiltered shots, threshold:",n,cutoff,
                  "two errors:",float(false_closed),float(false_fresh))
            return
    raise ArithmeticError("Failed to find a simple test")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    rows = physical_rows(load(UQ,directory())["97,97"])
    tables = []
    for name,law in (("closed pure bath dimension two",closed_law()),("independent noisy channels",independent_law())):
        (margin,setting,bits),table=check(law,rows)
        tables.append(table)
        print(name, "maximum common retention for these gates:",float(margin),setting,bits)
        print("All 1296 retained subprobabilities exact. Largest individual keep probability:",float(F(9,16)/margin))
    all_launch_test(*tables)
