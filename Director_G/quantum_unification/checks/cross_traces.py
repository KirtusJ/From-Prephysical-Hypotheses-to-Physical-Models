"""Generate the chart samples independently of TeX.

From the study root, run python checks/cross_traces.py --save for a new
TikZ coordinate include. Without --save, compare against the archived chart.
"""
import argparse
from pathlib import Path
import runpy
import numpy as np
from scipy.integrate import solve_ivp

root=Path(__file__).resolve().parents[1]
coef=runpy.run_path(str(root/'checks'/'cross_comparison.py'))['coefficients']
file=root/'math'/'transitcoordinates.tex'


def create():
    lines=[]
    for lam,style in ((1,'ink,densely dashed'),(3,'link'),(5,'copper,dash dot')):
        def rhs(y,pair):
            a,b=coef(y,lam)
            return [a*pair[1],b*pair[0]]
        sol=solve_ivp(rhs,(0,44),[1.,0.],t_eval=np.linspace(4.,44.,161),
                      method='DOP853',rtol=2e-13,atol=1e-15,max_step=.05)
        if not sol.success:raise RuntimeError(sol.message)
        lines.append(r'\draw[line width=1.1pt,'+style+'] plot coordinates {')
        for x,c in zip(sol.t,sol.y[0],strict=True):
            if not (-.10<c<.68):raise RuntimeError((lam,x,c))
            lines.append('  (%.2f,%.7f)'%(x,c))
        lines.append('};')
    return '\n'.join(lines)+'\n'


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',action='store_true')
    args=ap.parse_args()
    coords=create()
    if args.save:
        file.write_text(coords,encoding='ascii',newline='\n')
    elif file.read_text(encoding='ascii')!=coords:
        raise RuntimeError("chart rounding mismatch")
    print("PASS chart, 483 evaluations rounded to seven places")
