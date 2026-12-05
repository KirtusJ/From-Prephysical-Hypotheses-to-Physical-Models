"""Read only the five origin markers in Genske et al., PRL 110, 190601, Fig. 2(a)."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image


def extract(pdf,dpi,out):
    subprocess.run(["pdftoppm","-q","-f","3","-l","3","-singlefile","-r",str(dpi),
                    "-png",str(pdf),str(out)],check=True)
    with Image.open(out.with_suffix(".png")) as img:
        rgb=np.asarray(img)
    scale=dpi/420
    estimates=[]
    for top,bottom in [(1471,1717),(1756,2003),(2042,2289),(2328,2574),(2613,2860)]:
        ticks=[]
        for reference in (top,bottom):
            center=round(scale*reference)
            band=np.arange(center-round(3*scale),center+round(3*scale)+1)
            dark=rgb[band,round(scale*552)].max(axis=1)<80
            if not dark.any():
                raise ValueError("missing labeled axis tick")
            ticks.append(band[dark].mean())
        lo,hi=map(round,ticks)
        patch=rgb[lo:hi,round(scale*1075):round(scale*1110)]
        y,x=np.where(np.all(patch==[129,187,62],axis=2))
        if len(y)<4 or len(set(y))!=int(y.max()-y.min()+1):
            raise ValueError("missing or fragmented square marker")
        marker=lo+(int(y.max())+int(y.min()))/2
        estimates.append((ticks[1]-marker)/(ticks[1]-ticks[0]))
    return np.array(estimates)


if __name__=="__main__":
    pdf=Path(sys.argv[1])
    if sha256(pdf.read_bytes()).hexdigest()!="ccefcef192fbff9c7282317bfd43948358b2a555893138ea4fa070ac6c37beef":
        raise ValueError("unexpected source PDF")
    with TemporaryDirectory() as tmp:
        estimates=np.array([extract(pdf,dpi,Path(tmp)/"read") for dpi in (420,630,840)])
    rows=json.loads(Path(sys.argv[2]).read_text())["exact"]["rows"]
    for j,t in enumerate((0,4,8,12,16)):
        row=rows[t]
        origin=next(s for s in row["sites"] if s["x"]==0)
        a,b=origin["square"]
        print(t,"rendered",estimates[:,j].round(5),"square",(a+b*np.sqrt(2))/row["denominator"],
              "count",origin["count"]/row["denominator"])
