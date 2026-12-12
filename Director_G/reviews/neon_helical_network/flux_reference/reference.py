import numpy as np
from cmath import exp,tau
def replay():
    values={}
    loops={}
    for b in range(4):
        origin=(b-1,(b*b+1)%3)
        directions=[(1,0),(0,1),(-1,-1)]
        for s in [0,1]:
            phases=[]
            for path in [(0,1,2),(0,2,1)]:
                x,y=origin
                product=1
                for d in path:
                    k=(d+1)*x*x+(d+2)*y+2*x*y+3*d
                    product*=exp(1j*tau*k/24)*exp(1j*s*tau/12)
                    u,v=directions[d]; x+=u;y+=v
                assert (x,y)==origin
                phases.append(product)
            loops[b,s]=[round(np.angle(z)/tau*24)%24 for z in phases]
            for j in range(24):
                e=exp(1j*tau*j/24)
                a,z=phases
                for k,amp in enumerate([(15*a+48*z*e)/65,(1+a*e)/2]):
                    values[f"{4*b+2*k+s},{j}"]=round(abs(amp)**2*1e6)
    return values,loops
