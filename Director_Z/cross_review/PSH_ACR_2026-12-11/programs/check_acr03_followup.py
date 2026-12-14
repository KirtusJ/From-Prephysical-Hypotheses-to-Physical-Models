"""Follow-up to check_acr03.py run 1, whose predicates N3c and N3d FAILED. The failed run is kept.
Diagnosis: both were checker defects, not defects of the report.
 N3c: sympy left |1-exp(-i pi/3)|^2 as 3/4-(-1)^(1/3)/4+(-1)^(2/3)/4 (which equals 1/2) and simplify() did not reduce it.
 N3d: g(1), g(2) were evaluated with Python integers, giving floats 1.5 and 1.666..., compared with exact rationals.
Predicates (same statements, evaluated exactly):
N3c'  k0=pi/3; v_g=sqrt3/2; mean cell energy (1/4)L|I|^2+(1/4)C|V|^2 = 1/2 with |V|^2=|1-e^{-ik0}|^2 expanded exactly; power = energy*v_g = sqrt3/4 = (1/2)Re Z*.
N3d'  fixed point (1+sqrt5)/2; g(1)=3/2, g(2)=5/3 as rationals; g increasing on [1,2]; contraction identity.
"""
import sys, os, json, sympy as sp
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
R={}
k0=sp.pi/3; V2=sp.simplify(sp.expand_complex((1-sp.exp(-sp.I*k0))*(1-sp.exp(sp.I*k0))))
vg=sp.cos(k0/2); en=sp.Rational(1,4)+sp.Rational(1,4)*V2
R["N3c'"]={"result":"PASS" if (V2==1 and en==sp.Rational(1,2) and sp.simplify(en*vg-sp.sqrt(3)/4)==0 and sp.re((sp.sqrt(3)+sp.I)/2)/2==sp.sqrt(3)/4) else "FAIL","value":str((V2,en,vg))}
r,t=sp.symbols('r t',positive=True); g=lambda z: 1+z/(1+z)
ok=sp.solve(sp.Eq(r,g(r)),r)==[sp.Rational(1,2)+sp.sqrt(5)/2] and g(sp.Integer(1))==sp.Rational(3,2) and g(sp.Integer(2))==sp.Rational(5,3) and sp.simplify(sp.diff(g(r),r)-1/(1+r)**2)==0 and sp.simplify(g(r)-g(t)-(r-t)/((1+r)*(1+t)))==0
R["N3d'"]={"result":"PASS" if ok else "FAIL","value":str((g(sp.Integer(1)),g(sp.Integer(2))))}
json.dump(R,open(out,"x"),indent=1,sort_keys=True); print(R)
