"""Follow-up to check_own.py, whose H5 and H7 failed. Suspected cause, stated
before this run: the checker compared round(Rational, n), which returns a
float-backed value, with a Rational (the lesson "a checker compares exact
with exact", paid again). Each part is now tested separately and a printed
decimal v at n places is tested as |value - v| <= 5*10^-(n+1) in rationals.
The failed run is kept (runs/run1).

Predicates, fixed before this run:
 H5a K = [[5/4,-1/4],[-1/4,1/4]] from the amplitudes and terminal modes.
 H5b mu2(J) = 3/4.   H5c excess over 2 K_EE K_FF is 1/8.
 H5d |(r-1)^2/2 - 0.014792| <= 5e-7 at r = 1.172.
 H7a |P(Bin(17,1/5) <= 6) - 0.96234| <= 5e-6.
 H7b |P(7 <= Bin(17,3/5) <= 16) - 0.96502| <= 5e-6.
 H7c 17/(5/24) = 81.6 and 1 - 2/64 = 31/32.
 H8  (added; from the note's tag paragraph) with mu2 = 5/4, 3/4, 1/4:
     plus click mu2/6 = 5/24, 1/8, 1/24; plus and minus clicks total 5/24 in
     all three; plus fractions 1, 3/5, 1/5; squared odds 9/4 and 1/16 for
     independent and opposite; fraction (1+4h)/5 for agreement probability h.
"""
import sys, json
import sympy as sp
Q = sp.Rational; I = sp.I
out = sys.argv[1]; fh = open(out, 'x'); R = {}
amp = {'00': -Q(1, 2), '01': I/2, '10': Q(1, 2), '11': I/2}
tv = lambda S: sp.Matrix([sum(amp[h] for h in S if h[-1] == m) for m in '01'])
vE, vF = tv(['00', '01', '11']), tv(['10']); g = lambda u, v: sp.expand((u.H*v)[0, 0])
K = sp.Matrix([[g(vE, vE), g(vE, vF)], [g(vF, vE), g(vF, vF)]])
mu2 = sp.expand(2*K[0, 0]*K[1, 1] + 2*K[0, 1]*K[1, 0])
R['H5a'] = bool(K == sp.Matrix([[Q(5, 4), -Q(1, 4)], [-Q(1, 4), Q(1, 4)]]))
R['H5b'] = bool(mu2 == Q(3, 4)); R['H5c'] = bool(mu2 - 2*K[0, 0]*K[1, 1] == Q(1, 8))
R['H5d'] = bool(abs(Q(172, 1000)**2/2 - Q(14792, 10**6)) <= Q(5, 10**7))
B = lambda n, p, lo, hi: sum(sp.binomial(n, k)*p**k*(1-p)**(n-k) for k in range(lo, hi+1))
R['H7a'] = bool(abs(B(17, Q(1, 5), 0, 6) - Q(96234, 10**5)) <= Q(5, 10**6))
R['H7b'] = bool(abs(B(17, Q(3, 5), 7, 16) - Q(96502, 10**5)) <= Q(5, 10**6))
R['H7c'] = bool(17/Q(5, 24) == Q(816, 10) and 1 - Q(2, 64) == Q(31, 32))
base = 2*K[0, 0]*K[1, 1]; ok = True; h = sp.Symbol('h')
for m, click, frac in [(Q(5, 4), Q(5, 24), 1), (Q(3, 4), Q(1, 8), Q(3, 5)), (Q(1, 4), Q(1, 24), Q(1, 5))]:
    plus = m/6; minus = (2*base - m)/6
    ok &= plus == click and plus + minus == Q(5, 24) and plus/(plus + minus) == frac
ok &= (Q(3, 5)/Q(2, 5))**2 == Q(9, 4) and (Q(1, 5)/Q(4, 5))**2 == Q(1, 16)
ok &= sp.expand((h*Q(5, 4) + (1 - h)*Q(1, 4))/6/Q(5, 24) - (1 + 4*h)/5) == 0
R['H8'] = bool(ok)
json.dump(R, fh, indent=1); fh.close(); print(R)
