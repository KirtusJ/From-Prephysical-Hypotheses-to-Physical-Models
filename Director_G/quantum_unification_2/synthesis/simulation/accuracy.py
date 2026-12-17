"""Accuracy and falsification controls for the one asymptotic detector bin."""
from pathlib import Path
from math import fsum
import sys, csv, json, argparse
sys.path.insert(0,str(Path(__file__).resolve().parent))
from laboratory import Engine, FREQS, require, exact, build, bin_grid, evaluate

# All settings reached the execution set, including the coarse-step failure.
RUNS = ((256,16,8),(512,16,8),(1024,16,8),(2048,16,8),(4096,16,8),
        (3072,12,8),(5120,20,8),(4096,16,12),(4096,16,16))
MODE_LIMIT, GRAM_LIMIT, QUAD_LIMIT = 1e-7, 1e-9, 1e-6


def study(e, cfg):
    n,T,order = cfg
    e.setup(n,T)
    bins = bin_grid(order)
    traces, formula, maxmode, detail = [], [], 0., []
    for q in FREQS:
        rows = [(e.mode(q,s,z),exact(q,s,z)) for s,z,w in bins]
        require(len(rows)==order*order, "coverage")
        maxmode = max(maxmode,max(abs(a-b) for a,b in rows))
        traces.append(fsum(p[0]*g[2] for p,g in zip(rows,bins,strict=True)))
        formula.append(fsum(p[1]*g[2] for p,g in zip(rows,bins,strict=True)))
        detail.append((q,traces[-1],formula[-1]))
    err, spin = e.errors()
    obs = evaluate(traces)
    ref = evaluate(formula)
    require(len(e.diagnostics)==9*order**2, "missing mode")
    require(obs[0]==obs[2]==obs[3], "blind direction")
    return dict(steps=n,T=T,order=order,modes=len(e.diagnostics),C=obs[0],I=obs[1],
                gap=obs[1]-obs[0],swapped_C=obs[2],swapped_I=obs[3],
                mode_error=maxmode,gram=err,spin=spin,
                mean_error=max(abs(a-b) for a,b in zip(obs,ref,strict=True)),
                pass_mode=int(maxmode<MODE_LIMIT)),detail


def controls(e):
    rows = []
    # Singular, neutral, signed, and off-symmetry cases. p_z here is kinetic.
    e.setup(4096)
    def record(tag,p,q,s,z,a,d,off=0.,pot=0.):
        v,trace=e.mode(q,s,z,a,d,shift=off,offset=pot,nt=128)
        ref=exact(q,s,z,a,d)
        rows.append((tag,q,s,z,a,d,off,pot,v,ref,max(trace),v-ref))
        require(max(trace) <= 1.+GRAM_LIMIT and min(trace)>=0., "bound")
        if p:require(abs(v-ref)<MODE_LIMIT,tag)
        return v
    for q in [0,1,-2,4]:
        for s,z in [(0.,0.),(.1,.075),(.95,-.47)]:
            null=record("constant",True,q,s,z,0.,0.)
            require(null<1e-22,"stationary occupation")
            record("expansion",True,q,s,z,0.,.2)
            record("flat",True,q,s,z,1.,0.)
            base=record("proper",True,q,s,z,1.,.2)
            eq=record("gauge_shift",True,q,s,z,1.,.2,.375*q,.375*q)
            require(abs(eq-base)<1e-10,"residual gauge")
            wrong=record("wrong_shift",False,q,s,z,1.,.2,0.,.375*q)
            if q==1 and z==0:require(abs(wrong-eq)>1e-3,"insensitive adverse test")
    err, spin=e.errors()
    require(max(spin,err)<GRAM_LIMIT,"control unitarity")
    return rows


def write(path, columns, rows):
    with path.open("w", encoding="utf8", newline="") as file:
        out = csv.writer(file,lineterminator="\n")
        out.writerow(columns)
        out.writerows(rows)


def run(dest,exe):
    e=Engine(exe)
    experiments, channels=[], []
    for cfg in RUNS:
        x,y=study(e,cfg)
        experiments.append(x)
        channels.extend([(*cfg,*row) for row in y])
    ctl=controls(e)
    write(dest/"accuracy.csv",experiments[0].keys(),[v.values() for v in experiments])
    write(dest/"charges.csv",["steps","T","order","q","evolved","formula"],channels)
    write(dest/"adverse.csv",
          "control q s z A d canonical gauge evolved nominal_formula max_instant difference".split(),ctl)
    for row in experiments:
        require(row["gap"]>1. and max(row["gram"],row["spin"])<GRAM_LIMIT,"bin or Gram")
    for row in experiments[4:]:
        require(row["pass_mode"] and row["mean_error"]<90*MODE_LIMIT,"production tolerance")
    last=experiments[-1]
    for parm in ["C","I"]:
        require(max(abs(o[parm]-last[parm]) for o in experiments[4:])<QUAD_LIMIT,
                "bin refinement or cutoff")
    require(len(ctl)==72, "control count")
    print(f'{sum(o["modes"] for o in experiments)} grid modes, {len(ctl)} controls')
    print("Steps not passing absolute mode tolerance",
          [(a["steps"],a["T"],a["order"]) for a in experiments if not a["pass_mode"]])
    print("Highest resolution", json.dumps(last,allow_nan=False, sort_keys=True))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output",type=Path)
    ap.add_argument("--scratch",type=Path,help="private compilation folder")
    opts=ap.parse_args()
    dest=opts.output.resolve()
    dest.mkdir(parents=True,exist_ok=True)
    scratch=opts.scratch or dest/"build"
    scratch.mkdir(parents=True,exist_ok=True)
    run(dest,build(scratch))


if __name__=="__main__":
    main()
