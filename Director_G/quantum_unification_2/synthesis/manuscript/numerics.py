"""Compare all four numerical tables and both figure data sets with the study.

Use Python 3.11+ with python-flint 0.9.0. The optional --solve scratch-dir
repeats the four-component evolution for the points in Figure 1. Give a
new directory. It will retain its native object and library after the run.
Requires adjacent simulation/ and data/ from the same revision.
"""
import contextlib
import csv
import io
import math
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"source"
sys.path.insert(0,str(ROOT.parent/"simulation"))
import characters
import gauss
import laboratory


def need(a,b):
    if not a:
        raise ValueError(b)


def article(name):
    return (SRC/(name+".tex")).read_text(encoding="utf8")


def table(chapter):
    text=article(chapter)
    need(text.count(r"\begin{table}")==1,chapter)
    section=text.split(r"\begin{table}")[1].split(r"\end{table}")[0]
    body=section.split(r"\midrule",1)[1].split(r"\bottomrule")[0]
    rows=[]
    for s in body.splitlines():
        row=s.strip()
        if not row or row==r"\midrule":
            continue
        need(row.endswith(r"\\"),("row",row))
        rows.append([t.strip().strip("$") for t in row[:-2].split("&")])
    return rows


def counts():
    c,a=characters.spectra()
    need(characters.X==(1,1,1,-3,0) and characters.SWAP==(1,1,0,-3,1),"directions")
    need(characters.measured(c,characters.X)==characters.measured(c,characters.SWAP),"Weyl")
    rows=[]
    for h,g in [(c,characters.X),(a,characters.X),(a,characters.SWAP)]:
        m=characters.measured(h,g)
        need(set(m)==set(range(5)) and sum(m.values())==90,"charge support")
        rows.append([m[j] for j in range(5)])
    return rows


def exposures():
    rows=counts()
    expected=[]
    for label,d in zip([r"\co$ at $X_1$ or $X_2",r"\inco$ at $X_1",r"\inco$ at $X_2"],rows,strict=True):
        moments=[sum(j**v*w for j,w in enumerate(d)) for v in (2,4)]
        expected.append([label,*map(str,d+moments)])
    need(expected==table("Matter"),"charge table")
    gauss.ctx.prec=155
    R=gauss.R
    arg=(R(1),R(1),gauss.over(1,2),gauss.over(1,5))
    a=[gauss.mean(False,arg,j) for j in range(5)]
    c,d=[gauss.dot(row,a) for row in rows[:2]]
    z=90*a[0]
    actual=table("Opening")
    need(len(actual)==3,"exposure count")
    for row,j,V,y,t in zip(actual,(1,2,0),(characters.X,characters.SWAP,(0,)*5),
                           (c,c,z),(d,c,z),strict=True):
        need(row[:2]==[str(j),str(V).replace(" ","")] and len(row)==4,"generator")
        for x,value in zip(row[2:],(y,t),strict=True):
            need(len(x.split(".")[1])==5 and abs(value-R(x))<gauss.over(5,10**6),"reference count")
    print("Tables 1 and 2. Diagonal entries, weight counts, moments and central means.")


def corners():
    actual=table("Control")
    labels=["l_0","h_0","l_1","h_1",r"l_\infty",r"h_\infty","L","U","V_0",r"\alpha_*",r"\beta_*"]
    need([row[0] for row in actual]==labels,"extrema order")
    gauss.ctx.prec=155
    with contextlib.redirect_stdout(io.StringIO()):
        for k,physical in enumerate([False,True],start=1):
            column=gauss.contrast(physical,include_table=True)
            for row,t in zip(actual,column,strict=True):
                need(len(row)==3 and len(row[k].split(".")[1])==11,"precision")
                need(abs(gauss.R(row[k])-t)<gauss.over(1,10**11),"extrema entry "+row[0])
    print("Table 3. All 22 decimals within 1e-11 of the independently enclosed values.")


def scientific(x):
    a,b=format(float(x),".2e").split("e")
    return a+r"\times10^{"+str(int(b))+"}"


def convergence():
    with (ROOT.parent/"data/accuracy.csv").open(encoding="utf8",newline="") as f:
        raw=[r for r in csv.DictReader(f) if r["T"]=="16" and r["order"] in ("8","16")]
    expected=[[r["steps"],r["order"],scientific(r["mode_error"]),
               scientific(r["gram"]),format(float(r["gap"]),".9f")] for r in raw]
    need(len(raw)==6 and expected==table("Response"),"propagator table")
    print("Table 4. Mode error, Gram error and count differences from accuracy.csv.")




def spectrum_curves(engine=None):
    """The curves are pointwise evaluations. Their paths are illustrative."""
    errors=[]
    def pair(z):
        s=.1
        k=math.pi/2
        y=math.sqrt(s+z*z+1.44)
        def f(h):
            r=math.sqrt(h*h+.04)
            x=math.sqrt(s+(z+2*h)**2+.64)
            return (math.cosh(2*k*r)-math.cosh(k*(x-y)))/(2*math.sinh(k*x)*math.sinh(k*y))
        if engine is not None:
            for q in range(-4,5):
                errors.append(abs(engine.mode(q,s,z)-f(q)))
        prob=[(f(q)+f(-q))/2 for q in range(5)]
        return [sum(b*m for b,m in zip(prob,row,strict=True)) for row in rows]
    rows=counts()[:2]
    curves=[[],[],[]]
    for i in range(241):
        z=i/25
        c,a=pair(z)
        for j,(path,y) in enumerate(zip(curves,(c,a,a-c),strict=True)):
            x=z*1.4
            h=(y*.27+3.2 if j<2 else 1.23+y*.5)
            path.append(f"({x:.4f},{h:.4f})")
    styles=["sea","clay,dash pattern=on 5pt off 2.4pt","ink"]
    paths=[]
    for s,path in zip(styles,curves,strict=True):
        paths.append(r"\draw["+s+r",line width=1pt,line join=round] plot coordinates {")
        paths.extend(" ".join(path[t:t+5]) for t in range(0,len(path),5))
        paths.append("};")
    if engine is not None:
        need(len(errors)==len(engine.diagnostics)==241*9,"grid")
        gram,spin=engine.errors()
        print(len(errors),"modes, largest discrepancy",max(errors),"Gram",gram,"spin",spin)
        need(max(errors)<4.2e-12 and gram<1e-10 and spin<1e-10,"propagator")
    return "\n".join(paths)


def incoming_intervals():
    """Reachable radii of the two sets of occupied species, in units of m0."""
    dx=1.8
    coords=[]
    cj,ij=characters.X,characters.SWAP
    for i,V in enumerate([cj,ij,(0,)*5,cj]):
        h=abs(V[3]+V[4])
        for complete,values in [(True,[h]),(False,sorted(set(map(abs,V[:3]))))]:
            for q in values:
                a=q*(1 if i==3 else 2)
                l=math.sqrt(.05+max(a-.1,0)**2)
                r=math.sqrt(.15+(a+.1)**2)
                y=3.72-i+(.118 if complete else -.118)
                style="fill=sea,draw=sea" if complete else "fill=white,draw=clay"
                coords.append(r"\draw["+style+",line width=.85pt] "
                              f"({l*dx:.5f},{y-.071:.3f}) rectangle ({r*dx:.5f},{y+.071:.3f});")
    return "\n".join(coords)


def diagrams(engine):
    for name,tag,data in (("Response","SPECTRUM",spectrum_curves(engine)),
                          ("Preparation","FEEDING",incoming_intervals())):
        s=article(name)
        need(("% START "+tag+"\n"+data+"\n% END "+tag) in s,tag+" data")
    print("Figures 1 and 2. Spectrum coordinates and incoming momentum ranges.")


if __name__=="__main__":
    engine=None
    if sys.argv[1:]:
        need(len(sys.argv)==3 and sys.argv[1]=="--solve","use --solve new-directory")
        work=Path(sys.argv[2]).resolve()
        work.mkdir(exist_ok=False)
        engine=laboratory.Engine(laboratory.build(work))
        engine.setup(4096)
    exposures()
    corners()
    convergence()
    diagrams(engine)
