"""Follow-up to check_acr04.py run 1, predicate D1b FAILED (kept). Diagnosis to be tested here: the three polynomial
identities hold and the monotonicity range is -1<=c<=1; the failure was a structural comparison of two equal
sympy inequality objects. Predicate D1b' (exact, no structural comparison):
 (i) expand(f_c) at c=-1,0,1 equals x^2, x, 2x-x^2;
 (ii) f_c'(x)=1+c-2cx is linear in x, so f_c' >=0 on [0,1] iff f_c'(0)=1+c>=0 and f_c'(1)=1-c>=0;
      test membership for c in {-3/2,-1,-1/2,0,1/2,1,3/2}: monotone iff |c|<=1, by checking min over endpoints;
 (iii) for |c|<=1 the values stay in [0,1] (monotone with f(0)=0, f(1)=1).
"""
import sys, os, json, sympy as sp
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
x,c=sp.symbols('x c',real=True); f=x+c*x*(1-x)
i=[sp.expand(f.subs(c,v)-t)==0 for v,t in ((-1,x**2),(0,x),(1,2*x-x**2))]
fp=sp.diff(f,x); lin=sp.diff(fp,x,2)==0
ii={str(v): (min(fp.subs({c:v,x:0}),fp.subs({c:v,x:1}))>=0) for v in [sp.Rational(k,2) for k in range(-3,4)]}
okii=all(val==(abs(sp.Rational(k))<=1) for k,val in ii.items())
R={"D1b'":{"result":"PASS" if all(i) and lin and okii else "FAIL","value":str((i,lin,ii))}}
json.dump(R,open(out,"x"),indent=1); print(R)
