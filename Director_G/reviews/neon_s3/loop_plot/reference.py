"""Explicit two-color state propagation; no character table used."""
import numpy as np
def replay():
    r=np.array([[-0.5,-np.sqrt(3)/2],[np.sqrt(3)/2,-0.5]])
    a=np.diag([1.,-1.]); b=r@a
    values={}
    for k,c in enumerate([r,r.T]):
        for w,U in enumerate([a,b,c,a.T@b,a.T@c,b.T@c,a@b@c,b@a@c]):
            for j in range(24):
                phase=np.exp(2j*np.pi*j/24)
                detected=(np.eye(2)+phase*U)/2
                values[f"{8*k+w},{j}"]=round(np.sum(abs(detected)**2)*0.5e6)
    return values
