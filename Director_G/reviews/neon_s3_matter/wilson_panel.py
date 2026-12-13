"""Enumerate conjugated Wilson observables over F13; the sixth root maps to 4."""
from itertools import product
import numpy as np
p=13
root=4
assert pow(root,3,p)==12 and pow(root,2,p)!=1
I=np.eye(3,dtype=int)
W=np.array([[0,1,0],[1,0,0],[0,0,1]])
C=np.array([[1,1,2],[1,1,-1],[1,-1,0]])
Ci=C.T*np.array([1,2,3])*pow(6,-1,p)%p
def gate(label,k):
    phases=[0,3,2] if label=="B" else [0,8,4]
    diag=np.diag([pow(root,n*k%6,p) for n in phases])
    return Ci@diag@C%p if label=="B" else diag
def observable(word):
    o=W
    for letter,k in reversed(word):
        o=gate(letter,-k)@o@gate(letter,k)%p
    return o
def rank(rows):
    a=np.array(rows).reshape(-1,9).copy()%p
    n=0
    for col in range(9):
        piv=next((i for i in range(n,len(a)) if a[i,col]),None)
        if piv is None: continue
        a[[piv,n]]=a[[n,piv]]
        a[n]=a[n]*pow(int(a[n,col]),-1,p)%p
        for i in range(n+1,len(a)):
            a[i]=(a[i]-a[i,col]*a[n])%p
        n+=1
    return n
if __name__=="__main__":
    rows=[I]
    panel=[]
    alphabet=[("E",i) for i in (1,2)]+[("B",i) for i in range(1,6)]
    for depth in range(6):
        for word in product(alphabet,repeat=depth):
            o=observable(word)
            if rank(rows+[o])>len(rows):
                rows.append(o);panel.append(word)
        print(depth,len(rows),panel,flush=True)
        if len(rows)==9:break
    print(np.array(rows).reshape(-1,9).tolist())
