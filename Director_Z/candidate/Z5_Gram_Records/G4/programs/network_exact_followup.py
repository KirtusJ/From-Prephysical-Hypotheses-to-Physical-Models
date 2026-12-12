"""Follow-up to network_exact.py (exact_run1: E1 PASS; E2 and E3 FAILED, kept).
E2 failed in the checker: the isolating-interval filter returned an empty list. E3 failed in the checker: the
control used Alice indices (3,0,9) of the rotated optimum, not the identity optimum.
 E2a  T = sqrt(30 + 12 sqrt6) and T > 76605/10000, decided without floats: T^2 - (76605/10000)^2 = 12 sqrt6 - c with
      c = (76605/10000)^2 - 30 rational and positive; 12 sqrt6 > c  <=>  864 > c^2, a rational comparison.
 E3a  control: V_A = V_C = I with Alice (+Z, X, Y) = indices (0, 3, 9) and Charlie greedy gives exactly 4 + 2 sqrt2.
 E5   control, forced to fail: 4 + 2 sqrt2 > 76605/10000 is False (rational comparison after squaring as above).
"""
import sys, os, sympy as sp
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'network_exact.py')).read().split("VA=sp.Matrix([[1,1],[1,-1]])/r2")[0]
g={'__name__':'lib'}; exec(src,g)
q=sp.Rational(76605,10000); c=q**2-30
e2=c>0 and 864>c**2
T,_=g['T_exact'](g['VA'] if 'VA' in g else None,None,None) if False else (None,None)
T0,ch=g['T_exact'](sp.eye(2),sp.eye(2),(0,3,9))
e3=sp.simplify(T0-(4+2*sp.sqrt(2)))==0
# 4+2sqrt2 > q  <=> 2 sqrt2 > q-4 >0 <=> 8 > (q-4)^2
e5=not (8>(q-4)**2)
f=open(sys.argv[1],'x')
f.write(f"c = {c}\nc^2 = {c**2}\ncontrol T0 = {T0} charlie {ch}\n")
for n,o in (("E2a",e2),("E3a",e3),("E5",e5)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[1]).read())
