"""Analytical-review controls. No dynamics are simulated."""
from pathlib import Path
from itertools import product
from math import acos, cos, pi, sqrt
import json

def require(x, why):
    if not x:
        raise ValueError(why)

def run():
    # U^n has the three cube-root eigenvalues up to phase.
    # Fix the first root by a common rotation. The other two exponents
    # range over residues 1, 2 modulo 3 on the 3n-point grid.
    cases=0
    largest=0.
    for n in range(1,129):
        t=2*pi/(3*n)
        vals=[cos(j*t) for j in range(3*n)]
        top=max((3+2*(vals[i]+vals[j]+vals[i-j]))/9
                for i,j in product(range(1,3*n,3),range(2,3*n,3)))
        target=((1+2*cos(t))/3)**2
        largest=max(largest,abs(top-target))
        cases+=n*n
    require(largest<1e-13,'squared phasor check')
    # A common rotation by pi/6 towards blank, then a blank pump.
    d=pi/6
    require(pi/2>acos(sqrt(.5))+d,'backward counterexample')
    # Equal-prior, opposite rotations to a = pi/3 past coalescence.
    c2=cos(pi/3)**2
    require(abs(max(c2,1-c2)-.75)<1e-14,'discrimination counterexample')
    # Exact Hamiltonian test on the two integer blocks before normalization.
    H=[[2,2],[2,-2]]
    H2=[[sum(H[i][k]*H[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]
    require(H2==[[8,0],[0,8]] and H[0][0]==H[1][0],'even block')
    data=dict(root_choices=cases,n_min=1,n_max=128,max_squared_error=largest,
              asymptotic=sqrt(2/3)*(2*pi/3),four_step_p3=0,four_step_p4=.5,
              minimum_implied_if_backward=cos(5*pi/12)**2,
              equal_prior_success_at_pi_over_three=.75,even_block_square=H2)
    Path('controls.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8',newline='\n')
    print(data)
if __name__=='__main__':
    run()
