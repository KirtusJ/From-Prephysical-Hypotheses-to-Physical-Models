"""Arithmetic on reported rows, plus a two-level Strang ordering counterexample."""
from math import pi, sin
from fractions import Fraction as F
rows=[(0,1.208696,1.188797,.800377),(.5,1.369753,1.350918,.902703),
      (2,1.625436,1.653696,1.099020),(4,1.851017,1.923712,1.282384),
      (2*pi,1.938034,1.328475,.895668),(9,1.970153,1.940820,1.293857),
      (4*pi,1.985096,1.188797,.800377),(16,1.991272,1.880008,1.253031)]
print("J | threshold margin at coarse dt | coarse minus fine")
for j,fine,coarse,classical in rows:
    print(f"{j:10.6f} {coarse-4/3:+.6f} {coarse-fine:+.6f}")
lo,hi=F("1.208696"),F("1.369753")
print("Linear interpolation at fine cutoff",float((F(4,3)-lo)/(hi-lo)/2))
# Fine-grid values beyond endpoints are unknown; equally smooth increasing
# interpolations of the bracket move the threshold.
for exponent in [1,2,3]:
    print("monotone exponent and cutoff",exponent,0.5*float((F(4,3)-lo)/(hi-lo))**(1/exponent))
# A=4|1><1|, B=bX, half-A / full-B / half-A. Odd resonances
# conjugate the bare B evolution by Z, switching a Y-analyser probability.
print("Toy bare and odd-resonance Y probabilities",(1-sin(pi/2))/2,(1+sin(pi/2))/2)
