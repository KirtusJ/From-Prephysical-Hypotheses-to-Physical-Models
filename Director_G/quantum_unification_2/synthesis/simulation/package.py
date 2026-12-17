"""Assemble the interactive CPU simulation. Build from local source in fresh scratch."""
import argparse
import base64
import json
import math
import sys
from pathlib import Path

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from laboratory import build, Engine, bin_grid, nodes, WEIGHTS, require, sha

web=here.parent/"web"
OUT=257
N=OUT+1
GRID=dict(nx=51,ny=41,dz=.1,ds=.05,trace=256,end=257,half=16,binSteps=4096,mapSteps=1024)


def reference(engine):
    """Before the first WebAssembly result the viewer displays the native out map."""
    bins=[0.]*(2*N)
    field=[]
    off=[0.]*N
    engine.setup(GRID['binSteps'])
    for s,z,w in bin_grid(16):
        for i in range(9):
            f,trajectory=engine.mode(i-4,s,z,nt=GRID['trace'])
            for j,val in enumerate(trajectory+[f]):
                if i==4:
                    off[j]+=90*w*val
                for k in range(2):
                    bins[j*2+k]+=w*val*WEIGHTS[k][i]
    require(abs(bins[-2]-7.28358882)<1e-8 and abs(bins[-1]-9.04140135)<1e-8,"bin")
    require(abs(off[-1]-.14411301)<1e-8,"neutral")
    gram,spin=engine.errors()
    engine.setup(GRID['mapSteps'])
    for j in range(GRID['ny']):
        for i in range(GRID['nx']):
            ch=[engine.mode(a-4,GRID['ds']*j,GRID['dz']*i) for a in range(9)]
            field.extend(math.fsum(b*c for b,c in zip(count,ch,strict=True)) for count in WEIGHTS[:2])
    ng,ns=engine.errors()
    require(max(gram,ng,spin,ns)<1e-9,"diagnostics")
    limits=[2.75,15.,17.5]
    for c,i in zip(field[::2],field[1::2],strict=True):
        require(abs(c-i)<limits[0] and c<limits[1] and i<limits[2],"preview scale")
    return dict(bins=bins,off=off,field=field,p=[1.,1.,.5,.2],G=GRID,limits=limits,preview=True)


def materialize(target,payload):
    html=(web/"lab.html").read_text(encoding="utf8")
    keys={"__STYLE__":(web/"lab.css").read_text(encoding="utf8"),
          "__UI__":(web/"lab.js").read_text(encoding="utf8"),
          "__WORKER__":(web/"solve.js").read_text(encoding="utf8"),
          "__PAYLOAD__":json.dumps(payload,separators=(',',':'),allow_nan=False)}
    for key,body in keys.items():
        require(html.count(key)==1 and '</script' not in body.lower() and
                '</style' not in body.lower(),"template")
        html=html.replace(key,body)
    require("https:" not in html and "http:" not in html and
            "connect-src 'none'" in html,"offline scope")
    target.write_text(html,encoding="utf8",newline="\n")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("build",type=Path,help="a new scratch directory")
    args=ap.parse_args()
    work=args.build.resolve()
    work.mkdir(parents=True,exist_ok=False)
    binary=build(work,True)
    wasm=base64.b64encode(binary.read_bytes()).decode("ascii")
    data=reference(Engine(build(work)))
    payload=dict(reference=data,quad=nodes(16),weights=WEIGHTS,wasm=wasm)
    target=work/"DiracSpectrum.html"
    materialize(target,payload)
    print(binary.name,sha(binary))
    print(target.name,sha(target),target.stat().st_size,"bytes")


if __name__=="__main__":
    main()
