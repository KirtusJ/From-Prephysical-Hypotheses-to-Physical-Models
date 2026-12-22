"""Rational comparisons for the real collision and the Gaussian rank criterion."""
from fractions import Fraction as Q
from pathlib import Path
import json
from curves import CURVES, S, isolate, need

def results():
    base=Path(__file__).resolve().parents[1]/"records"
    cluster=json.loads((base/"cluster.json").read_bytes())
    spec=json.loads((base/"spectrum.json").read_bytes())
    need(Q(cluster["absolute_a2_strictly_below"])<=Q(1,10**100),"A2")
    need(Q(cluster["a4_open"][0])>689,"A4")
    need(Q(spec["numerators"][1]-1,spec["denominator"]*64)>860,"A6")
    need(cluster["bound_all"]==2000000,"majorant")
    eps=Q(1,10**100)
    tau=Q(1,4*10**103)
    residual=-2*eps+12*689*tau-120*2000000*tau**2
    need(residual>0,"late collision")
    end=2*10**52
    need(8*eps**2*end**4<46080*860**2,"energy monotonicity")
    # Bound the change of the Fourier profile when a near-central pair moves.
    b=80
    bound=2*81**2
    value=bound*(b*b+2*b**3)
    derivative=bound*(b+b*b+b+3*b*b+2*b**3)*8*b
    need(max(value,derivative)*2*Q(1,10**102)<Q(1,S),"sign transfer")
    count=isolate(234446,CURVES[234446],perturb=True)
    need(count["central_sign"]==1 and count["root_number"]==1 and
         len(count["interior_brackets"])==2,"outer signs")
    return dict(T_collision_strictly_above=10**103,T_energy_decreases_through=end,
                value_quotient_bound=value,derivative_quotient_bound=derivative,
                sign_denominator=S,robust_brackets=count["interior_brackets"])

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
