"""Independent scalar-ray truth points. Arclength and normal Jacobi equations.
Dimensionless log scale. No interpolation or smoothing of first-contact times."""
from math import sin,cos,exp,pi,hypot,log,sqrt
from pathlib import Path
from scipy.integrate import solve_ivp
h=.1
a=1/(4+sqrt(15))
t0=.2079168388094413276591636520628098065
def need(t,name):
    if not t:raise ValueError(name)
def deriv(u,y):
    p,z,b,L,B=y
    t=exp(u)
    sn,cs=sin(b),cos(b)
    x,z0=0.,0.
    V=1.
    Vee=0
    for zz in (z-t,z+t):
        r=hypot(p,zz)
        m=.5/r
        V+=m
        x-=m*p/r**2
        z0-=m*zz/r**2
        Vee+=m*(3*((p*cs-zz*sn)/r)**2-1)/r**2
    A=1/(h*V*V)
    an=-2*A*(sn*x+cs*z0)/V
    v=(cs*x-sn*z0)/V
    return p-A*sn,z-A*cs,-2*A*v,L-A*B,2*A*(3*v*v-Vee/V)*L-an*B
def cut(u,y):return y[0]
cut.terminal=True
cut.direction=-1
def flight(theta,begin=2.e-8,end=3.,rtol=3.e-13):
    need(0<=theta<=pi/2,'label')
    y=[a*sin(theta),a*cos(theta),theta,a,1.]
    sol=solve_ivp(deriv,(log(begin),log(end)),y,method='DOP853',events=cut if theta else None,rtol=rtol,atol=rtol*.01,max_step=.08,dense_output=True)
    need(sol.success,'ODE')
    return sol
def test():
    for deg in [90,89,85,80,70,60,45,30,20,10,5,2,1,0]:
        y=flight(deg*pi/180,end=9)
        p,z,b,L,B=y.y[:,-1]
        t=exp(y.t[-1])
        print('%2d %s %10.6f %10.6f %10.6f %9.5f %9.5f %12.4g'%(deg,'hit' if y.status==1 else 'live',t,p/t,z/t, b,L,B))
        if deg==90:need(abs(t-t0)<3.e-12,'equator')
if __name__=='__main__':test()
