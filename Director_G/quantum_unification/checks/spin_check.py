"""Optional NumPy stress test for Q3. No Monte Carlo inference.
Compare the concurrence block formula with singular values reconstructed
from the four controlled coherent vectors, leaving both local phases free.
The sampled Gram matrices need not come from localized sources.
"""
import numpy as np
from math import sqrt,exp,sin,pi
R=np.random.default_rng(6789134)
Y=np.array([[0,-1j],[1j,0]])
J=np.kron(Y,Y)
lab=np.array([(1,1),(1,-1),(-1,1),(-1,-1)])
def spectral(r):
  a,v=np.linalg.eigh(r)
  if a.min()<-2e-14: raise ValueError('rho')
  V=v*np.sqrt(np.maximum(a,0.))
  s=np.linalg.svd(V.T@J@V,compute_uv=False)
  return max(0,s[0]-sum(s[1:])), -sum(np.minimum(0,np.linalg.eigvalsh(r.reshape(2,2,2,2).swapaxes(1,3).reshape(4,4))))
errs=np.zeros(5)
n=0
for _ in range(4096):
  th0,th1,th2=R.uniform(-8,8,size=3)
  A,B=np.exp(R.uniform(-4,2,size=2))
  z=R.random()**.5*np.exp(1j*R.uniform(-pi,pi))*sqrt(A*B)
  M=np.array([[A,z],[z.conjugate(),B]])
  G=lab@M@lab.T/4
  t=lab[:,0]*lab[:,1]*th0/4+lab[:,0]*th1+lab[:,1]*th2
  u=1j*t-G.diagonal()/2
  Z=np.exp(u[:,None]+u.conj()[None,:]+G.T)
  loop=Z[0,1]*Z[0,2]*Z[0,3].conjugate()
  r=Z/4
  c,n0=spectral(r)
  a,b=exp(-A/2),exp(-B/2)
  p=b*np.exp(1j*(th0+z.imag)/2)
  q=a*np.exp(1j*(th0-z.imag)/2)
  d,e=a*b*exp(-z.real),a*b*exp(z.real)
  c2=max(0,(sqrt((d-e)**2+4*(p+q).imag**2)-sqrt((2-d-e)**2-4*(p-q).real**2))/4)
  f,g=R.random(2)
  t=2*np.sqrt(np.kron([f,1-f],[g,1-g]))
  cc,nn=spectral(t[:,None]*t[None,:]*r)
  if c>1e-8:n+=1
  errs=np.maximum(errs,[abs(loop/abs(loop)-np.exp(1j*th0)),abs(c-c2),abs(cc-c*(4*sqrt(f*(1-f)*g*(1-g)))),max(2*nn-cc,2*n0-c),c-sqrt(a*b)*abs(sin(th0/2))])
if not (0<n<4096 and np.isfinite(errs).all() and errs.max()<5e-10):raise ValueError((n,errs))
print('PASS 4096 coherent matrices, entries with concurrence above 1e-8',n)
print('Maximum residuals for phase, concurrence, filter, negativity excess and survival excess',errs)
