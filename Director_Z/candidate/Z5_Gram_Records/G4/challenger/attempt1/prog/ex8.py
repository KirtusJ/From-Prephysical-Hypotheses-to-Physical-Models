"""E1 exact: M=8 maximizer (U1=I on A, U2=[[1,r^3],[1,-r^3]]/sqrt2 on C, r=exp(2pi i/8), Alice -Z,X,Y; Charlie per-z best over M=8 options) equals 2+4*sqrt2 exactly."""
import sys; sys.argv=[sys.argv[0]]
import sympy as sp
from t24 import *
out=open('../res_ex8.txt','x')
r=sp.exp(2*sp.pi*sp.I/8); s2=sp.sqrt(2)
R=rhos(sp.eye(2),sp.Matrix([[1,r**3],[1,-r**3]])/s2)
T,ch=T_total(R,{1:-Z,2:X,3:Y},8)
ok=sp.simplify(T-(2+4*s2))==0
s=f'E1 T={T} {[c[0] for c in ch]} {"PASS" if ok else "FAIL"}'; print(s); out.write(s+'\n'); out.close()
