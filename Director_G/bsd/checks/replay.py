"""Offline replay of arithmetic and analytic certificates. No network access."""
import argparse
import json
import sys
from pathlib import Path
from fractions import Fraction as Q

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import curves
import descent
import sampling
import scales
import spectrum
import shifts
import hankel

def load(name):
    return json.loads((HERE.parent/"records"/(name+".json")).read_bytes(),
                      object_pairs_hook=unique)

def unique(pairs):
    out=dict(pairs)
    curves.need(len(out)==len(pairs),"duplicate JSON field")
    return out

def compare(expected,actual):
    def encoded(obj):
        return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)
    curves.need(encoded(expected)==encoded(actual),"record mismatch")

def reproduce(name,actual):
    compare(load(name),actual)
    print("MATCH",name,flush=True)

def must_fail(reason,f):
    try:
        f()
    except ArithmeticError as err:
        if str(err)==reason:
            return 1
        raise
    raise RuntimeError("mutation survived "+reason)

def negatives(poly,samples):
    total=0
    total+=must_fail("duplicate JSON field",lambda:unique([("N",0),("N",1)]))
    total+=must_fail("record mismatch",lambda:compare({"rank":1},{"rank":True}))
    total+=must_fail("polynomial size",lambda:spectrum.verify(poly[:-1]))
    total+=must_fail("polynomial size",lambda:spectrum.verify([True]+poly[1:]))
    total+=must_fail("boundary modulus",lambda:spectrum.verify([0]*len(poly)))
    total+=must_fail("imaginary-axis sign",lambda:spectrum.verify([-v for v in poly]))
    total+=must_fail("unit disk count",lambda:spectrum.verify([100*spectrum.D]+[0]*(len(poly)-1)))
    data,work=samples
    total+=must_fail("second",lambda:sampling.results(([data[0],(Q(1),Q(1))]+data[2:],work)))
    total+=must_fail("coefficient 6",lambda:sampling.results((data[:3]+[(Q(0),Q(0))]+data[4:],work)))
    g,err=shifts.shifted(data)
    q,s=shifts.inverse(g)
    # Allow a small relative error in the inverse object only if the
    # resulting certified norm still suffices. A zero inverse cannot pass.
    total+=must_fail("inverse residual",lambda:shifts.certify(g,err,[0]*len(q),s))
    s[-1]+=shifts.D//10**80
    total+=must_fail("logarithmic residual",lambda:shifts.certify(g,err,q,s))
    n=234446
    orig=descent.INPUT[n]
    p0,pts,pairs=orig
    try:
        descent.INPUT[n]=(p0,[(0,0)]+pts[1:],pairs)
        total+=must_fail("invalid rational point",lambda:descent.lower(n))
        descent.INPUT[n]=(p0,pts,[pairs[0]]*len(pairs))
        total+=must_fail("insufficient independence",lambda:descent.lower(n))
        descent.INPUT[n]=(2,pts,pairs)
        total+=must_fail("bad irreducibility witness",lambda:descent.lower(n))
    finally:
        descent.INPUT[n]=orig
    print("REJECTED",total,"deliberate alterations",flush=True)

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--arb",action="store_true",help="also repeat the Arb integrations")
    args=cli.parse_args()
    ranks=descent.results()
    curves.need([v["lower"] for v in ranks]==[1,2,3,4] and
                all(v["lower"]==v["upper"] for v in ranks),"rank certificates")
    reproduce("arithmetic",ranks)
    reproduce("critical",curves.results())
    # Sampling reconstructs coefficients independently of the spectral record.
    samples=sampling.sample(shifts.M)
    reproduce("sampling",sampling.results(samples))
    p=load("spectrum")["numerators"]
    reproduce("spectrum",spectrum.verify(p))
    reproduce("scales",scales.results())
    reproduce("shifts",shifts.results(samples))
    reproduce("hankel",hankel.results())
    negatives(p,samples)
    if args.arb:
        import collision
        import cluster
        import flint
        print("python-flint",flint.__version__,flush=True)
        reproduce("collision",collision.results())
        reproduce("cluster",cluster.results())
        reproduce("spectrum",spectrum.results())
    else:
        print("SKIP Arb integration (--arb to enable)")
    print("Separate checks for Lean, source pins and external exports. See README.md.")

if __name__=="__main__":
    main()
