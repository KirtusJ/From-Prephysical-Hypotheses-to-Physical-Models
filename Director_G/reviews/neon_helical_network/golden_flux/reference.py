"""Independent full cell-coordinate scatter/push in A_x=-2*pi*f*y, A_y=0."""
from math import sqrt,pi
import numpy as np
F=((sqrt(5)-1)/2,3/5,5/8)
T=60
def series(f):
    N=2*T+3
    origin=T+1
    state=np.zeros((N,N,3),complex)
    state[origin,origin,0]=1
    relative_y=np.arange(N)[None,:]-origin
    phases=[np.exp(-2j*pi*f*relative_y),1,np.exp(2j*pi*f*(relative_y-.5))]
    directions=((1,0),(0,1),(-1,-1))
    out=[]
    for n in range(1,T+1):
        scatter=2*state.sum(axis=2,keepdims=True)/3-state
        for rail,(dx,dy) in enumerate(directions):
            state[:,:,rail]=np.roll(scatter[:,:,rail]*phases[rail],(dx,dy),axis=(0,1))
        assert abs(np.vdot(state,state).real-1)<5e-13
        if n%3==0:
            out.append(np.vdot(state[origin,origin],state[origin,origin]).real)
    return np.array(out)
if __name__=='__main__':
    table=np.array([series(f) for f in F]).T
    for i,row in enumerate(table): print(3*(i+1),*(f'{z:.9f}' for z in row))
