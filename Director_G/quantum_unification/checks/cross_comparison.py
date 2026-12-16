"""Floating comparison for Q19 with time y=log(4/s).

This check never enters the rational certificate. Requires SciPy and NumPy.
"""
import numpy as np
from scipy.integrate import solve_ivp


def coefficients(y,lam):
    s = 4*np.exp(-y)
    r = 1+s
    a = (1+r*r)*0.5
    b = 1/(a*a)
    ell = r/a
    d_over_s = (1+s/2)*(1+a)*(1+a*a)/(a**4)
    return a*(s*a*a+(lam-b)/d_over_s)/ell, -s*s*ell*d_over_s/a


def run(lam):
    def rhs(y,state):
        c,p,cc,pp=state
        a,b=coefficients(y,lam)
        return a*p,b*c,a*pp,b*cc
    times = [0.,4.,8.,12.,20.,28.,36.,44.]
    sol = solve_ivp(rhs, (0.,times[-1]),[1.,0.,0.,1.], t_eval=times,
                    method='DOP853',rtol=3e-13,atol=2e-15,max_step=0.20)
    if not sol.success:
        raise RuntimeError(sol.message)
    c,p,cc,pp = sol.y
    err = np.max(np.abs(c*pp-cc*p-1))
    if not err<2e-10:
        raise RuntimeError(err)
    print('lambda, max determinant residual',lam,err)
    print('y     c(1,0)         P(1,0)           c(0,1)         P(0,1)')
    for y,u in zip(times,sol.y.T,strict=True):
        print('%2d '%y+' '.join('%15.11f'%v for v in u))
    if lam==3 and np.max(np.abs([p[-1]-0.027510466812026, pp[-1]-2.100397686574213]))>1e-9:
        raise RuntimeError("endpoint coefficient")
    if max(abs((v[-1]-v[-2])/8-(lam-1)*w[-1]/4)
           for v,w in ((c,p),(cc,pp)))>2e-9:
        raise RuntimeError("late slopes")


if __name__=="__main__":
    for mode in (1,3,5):
        run(mode)
