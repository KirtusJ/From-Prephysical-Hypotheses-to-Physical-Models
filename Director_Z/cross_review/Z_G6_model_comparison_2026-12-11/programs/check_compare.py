"""Comparison of this side's class with G6's signed-record classes v0.1 (ad73da1, README read only). Predicates fixed
before the first run. Exact arithmetic (sympy); cube roots of unity as exact algebraic numbers.
Contrast as G6 defines it: C_ij = (P_ij - P_i - P_j) / (2 sqrt(P_i P_j)), arms with unit strength, one port.
 K1  F3 = [w^(jk)] (w = e^{2 pi i/3}) satisfies F3* F3 = 3 I, every entry a cube root of unity (so it is a class step).
     Its row 1 sends arms with gains 1, w, w^2 into one port. Under the square, P_i = 1, P_ij = |z_i + z_j|^2, and
     C_AB = C_BC = C_CA = -1/2; the sum -3/2 violates G6's face 1 + x + y + z >= 0.
 K2  Under the count the same port weighs by path counts: P_i = 1, P_ij = 2, so every C_ij = 0 and all four faces of
     G6's region hold (1 + v.(0,0,0) = 1 >= 0).
 K3  G6's own bundled integer arms (1,-1,0), (0,1,-1), (-1,0,1) in three record classes give, under its S3,
     P_i = 2, P_ij = 2, C_ij = -1/2: the same three contrasts as K1.
 K4  With records in an orthonormal basis, Theorem B's Gram form |sum_i s_i r_{c_i}|^2 equals G6's S3 response
     sum_c (sum_{i: c_i = c} s_i)^2, for every assignment of 3 arms, signs in {+1,-1}, classes in {0,1,2} (216 cases).
 K5  Control, forced failure: with two records of overlap 1/2 the Gram form differs from S3 on the assignment
     (s = (+1,+1), classes (0,1)): 3 against 2.
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
w = sp.exp(2*sp.pi*sp.I/3)
def nz(e): return sp.simplify(sp.expand_complex(e)) == 0
F3 = sp.Matrix(3, 3, lambda j, k: w**(j*k))
G = sp.simplify((F3.H*F3).applyfunc(lambda e: sp.simplify(sp.expand_complex(e))))
k1a = G == 3*sp.eye(3) and all(nz(e**3 - 1) for e in F3)
z = [F3[1, k] for k in range(3)]
def C(Pij, Pi, Pj): return sp.simplify((Pij - Pi - Pj)/(2*sp.sqrt(Pi*Pj)))
def sq(a): return sp.simplify(sp.expand_complex(a*sp.conjugate(a)))
pairs = [(1, 2), (2, 0), (0, 1)]
Csq = [C(sq(z[i] + z[j]), sq(z[i]), sq(z[j])) for i, j in pairs]
faces = [v for v in itertools.product([1, -1], repeat=3) if v[0]*v[1]*v[2] == 1]
R['K1_C'] = [str(c) for c in Csq]
R['K1'] = bool(k1a and all(c == sp.Rational(-1, 2) for c in Csq) and sp.simplify(1 + sum(Csq)) < 0)
Ccount = [C(2, 1, 1) for _ in pairs]
R['K2'] = bool(all(c == 0 for c in Ccount) and all(1 + sum(vi*c for vi, c in zip(v, Ccount)) >= 0 for v in faces))
V = [sp.Matrix([1, -1, 0]), sp.Matrix([0, 1, -1]), sp.Matrix([-1, 0, 1])]
Cb = [C((V[i] + V[j]).dot(V[i] + V[j]), V[i].dot(V[i]), V[j].dot(V[j])) for i, j in pairs]
R['K3_C'] = [str(c) for c in Cb]; R['K3'] = all(c == sp.Rational(-1, 2) for c in Cb)
E = sp.eye(3); bad = 0; n = 0
for s in itertools.product([1, -1], repeat=3):
    for c in itertools.product(range(3), repeat=3):
        n += 1
        vec = sum((s[i]*E[:, c[i]] for i in range(3)), sp.zeros(3, 1))
        gram = vec.dot(vec)
        s3 = sum(sum(s[i] for i in range(3) if c[i] == cl)**2 for cl in range(3))
        bad += gram != s3
R['K4_cases'] = n; R['K4_fail'] = bad; R['K4'] = bad == 0 and n == 216
r0 = sp.Matrix([1, 0]); r1 = sp.Matrix([sp.Rational(1, 2), sp.sqrt(3)/2])
v = r0 + r1; gram = sp.simplify(v.dot(v)); s3 = 1**2 + 1**2
R['K5_gram_vs_S3'] = [str(gram), s3]; R['K5'] = bool(gram != s3 and gram == 3)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
