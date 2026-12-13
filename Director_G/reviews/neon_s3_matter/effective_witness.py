"""Construct a short approximate target preparation on the effective eighth-root clock."""
import numpy as np
from itertools import product
from neon_eighth_search import C, ci
z=np.exp(-1j*np.pi/4)
gates=[np.diag([1,z**(2*n),z**n])@ci@np.diag([1,z**(3*m),z**(2*m)])@C/6
       for m,n in product(range(1,8),repeat=2)]
labels=list(product(range(1,8),repeat=2))
target=np.array([1,1,0])/np.sqrt(2)
candidates=np.array([[1.,0,0]],complex)
words=[()]
for depth in range(1,10):
    states=np.einsum('gij,bj->bgi',gates,candidates).reshape(-1,3)
    scores=abs(states@target)**2
    best=int(scores.argmax())
    word=words[best//49]+(labels[best%49],)
    print(depth,scores[best],word,flush=True)
    new=[]
    keys=set()
    for idx in np.argsort(-scores):
        v=states[idx]
        key=tuple(np.round((v*np.exp(-1j*np.angle(v[np.argmax(abs(v))]))).view(float),10))
        if key in keys:continue
        keys.add(key);new.append(idx)
        if len(new)==600:break
    words=[words[i//49]+(labels[i%49],) for i in new]
    candidates=states[new]

# Verify the five-pair witness by exact coefficient arithmetic.
from neon_eighth_search import rotate
word=((6,6),(1,3),(6,4),(3,4),(3,4))
v=np.zeros((3,4),dtype=np.int64);v[0,0]=1
for m,n in word:
    h=C@v
    h[1]=rotate(h[1],3*m);h[2]=rotate(h[2],2*m)
    v=ci@h
    v[1]=rotate(v[1],2*n);v[2]=rotate(v[2],n)
a,b,c,d=map(int,v[0]+v[1])
A=a*a+b*b+c*c+d*d;B=a*b+b*c+c*d-a*d
print("Exact fidelity (A+B sqrt(2))/den",A,B,2*36**len(word))
