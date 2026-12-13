"""Spectral evolution in the full eight-state spin+probe Hilbert space."""
import numpy as np
def replay():
    eye=np.eye(2);low=np.array([[0.,1.],[0.,0.]])
    def kron(a,b,c):return np.kron(a,np.kron(b,c))
    first=kron(low,low.T,eye); second=kron(low,eye,low.T)
    out={}
    for j in range(41):
        t=np.pi*j/160
        c,s=np.cos(t),np.sin(t)
        h=-s*(first+first.T)+c*(second+second.T)
        init=np.zeros(8);init[6]=c;init[5]=s
        w,V=np.linalg.eigh(h)
        state=V@(np.exp(-1j*w*np.pi/2)*(V.T@init))
        probability=float(np.vdot(state[:4],state[:4]).real)
        assert abs(probability-np.cos(2*t)**2)<1e-12
        for k in [0,1]:
            out[f"{k},{j}"]=round(probability*1e6)
            out[f"{k+2},{j}"]=round(np.vdot(state,state).real*1e6)
    return out
