"""Exploratory Chebyshev expansion of a 10-vertex stem and a quadrant."""
import numpy as np
from scipy.special import jv
def step(v,N):
    q=v[10:].reshape(N,N)
    w=np.empty_like(v)
    w[0]=-v[1];w[1:10]=v[:9]-v[2:11]
    z=w[10:].reshape(N,N)
    z[0]=0;z[0,0]=v[9]
    z[1:]=q[:-1];z[:-1]-=q[1:]
    z[:,1:]+=q[:,:-1];z[:,:-1]-=q[:,1:]
    return w
def scan(N=256):
    a=np.zeros(N*N+10);a[0]=1
    b=step(a,N)/4
    t=np.array([8,10,12,16,20,24,28,32,40,48,56,64,72,80,88,96,104,112])
    z=jv(0,4*t)[:,None]*a+2*jv(1,4*t)[:,None]*b
    for k in range(2,560):
        a,b=b,a+step(b,N)/2
        z+=2*jv(k,4*t)[:,None]*b
    for i,v in enumerate(z):
        print(t[i],round(v[:10]@v[:10],7),round((v[10:].reshape(N,N)[2:,2:]**2).sum(),7),round(v@v,10))
if __name__=='__main__':scan()
