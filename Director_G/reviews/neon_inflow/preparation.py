"""Generate integer initial coefficients for the guest from the specified packet."""
from pathlib import Path
from transport import modes, np
from math import exp
N=192
env=np.array([exp(-(x-N//2)**2/(4*12**2)) for x in range(N)])
env/=np.linalg.norm(env)
basis,_=modes()
target=Path(__file__).with_name("preparation.h")
def row(x):
    return "{"+",".join(str(round(10**7*float(y))) for y in x)+"}"
target.write_text("static const long env[192]="+row(env)+";\nstatic const long prep[2][40]={"+",".join(row(basis[:,i].real) for i in (2,3))+"};\n")
