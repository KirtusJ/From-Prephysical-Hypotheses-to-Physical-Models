"""Validate the measured RK4 series against the damped oscillator solution."""
import csv
from math import cos,exp,sin,sqrt
from pathlib import Path

def analytic_readout(b,T):
    omega=sqrt(b-1/4)
    correction=exp(-3*T/4)*(cos(omega*T)+3*sin(omega*T)/(4*omega))
    return (1-correction)/(b+5/16)

def verify():
    with Path(__file__).with_name("observations.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    domain={(b,m,T) for b in (1,4) for m in (64,128,256) for T in (4,8,16,32)}
    seen=set();errors={64:[],128:[],256:[]}
    for row in rows:
        b,m,T=(int(row[k]) for k in ("b","steps_per_unit","T"))
        if (b,m,T) in seen or (b,m,T) not in domain:raise ValueError(row)
        seen.add((b,m,T))
        y=int(row["fixed_point_readout"])/10**15
        error=abs(y-analytic_readout(b,T))
        if error>=3e-9*(64/m)**4+5e-13:raise ValueError((row,error))
        errors[m].append(error)
    if seen!=domain:raise ValueError("Incomplete grid")
    return {m:max(v) for m,v in errors.items()}

if __name__=="__main__": print(verify())
