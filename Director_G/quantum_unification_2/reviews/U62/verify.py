"""U62. Exact finite SU(5) contractions and counterterm checks.
Python 3.10+ standard library. The loop formulae are physical inputs.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, pi


def check(condition, what):
    if not condition:
        raise ArithmeticError(what)


def add(x, y, a=1):
    z = x.copy()
    for ij, v in y.items():
        z[ij] = z.get(ij, 0) + a*v
        if not z[ij]:
            del z[ij]
    return z


def scale(x, a):
    return {ij: a*v for ij, v in x.items() if a*v}


def tr(x):
    return sum(v for (i, j), v in x.items() if i == j)


def transpose(x):
    return {(j, i): v for (i, j), v in x.items()}


def mul(x, y):
    z = {}
    for (i, j), v in x.items():
        for (k, l), w in y.items():
            if j == k:
                z = add(z, {(i, l): v*w})
    return z


def dot(x, y):
    return sum(v*y.get(k, 0) for k, v in x.items())


def diag(*entries):
    return {(i, i): v for i, v in enumerate(entries) if v}


N = range(5)
pairs = list(combinations(N, 2))
antisymmetric = [{(i, j): 1, (j, i): -1} for i, j in pairs]
basis = [{(i, j): 1} for i in N for j in N if i != j]
basis += [diag(*([1]*i+[-i])) for i in range(1, 5)]
# Complexified generator contraction = sum w_i r_i tensor transpose(r_i).
weights = [Q(1, 2*dot(x, x)) for x in basis]
D = diag(2, 2, 2, -3, -3)


def ten(x):
    z = {}
    for j, t in enumerate(antisymmetric):
        t1 = add(mul(x, t), mul(t, transpose(x)))
        for i, k in enumerate(pairs):
            if k in t1:
                z[i, j] = t1[k]
    return z


def gauge():
    check(len(basis) == 24 and all(tr(x) == 0 for x in basis), "adjoint")
    check(all(dot(x,y) == 0 for x,y in combinations(basis,2)), "orthogonal")
    for i,j,k,l in product(N, repeat=4):
        p = sum(w*x.get((i,j),0)*x.get((l,k),0) for w,x in zip(weights,basis))
        target = Q((i == l)*(j == k),2)-Q((i == j)*(k == l),10)
        check(p == target, "completeness")
    sectors = [
        ("5", 5, lambda x:x, Q(12,5), Q(21,20)),
        ("5bar", 5, lambda x:scale(transpose(x),-1), Q(12,5), Q(-21,20)),
        ("10", 10, ten, Q(18,5), Q(7,20)),
    ]
    ds = {}
    for label, n, rep, casimir, factor in sectors:
        c = {}
        contractions = []
        for x,w in zip(basis,weights):
            c = add(c,mul(rep(x),rep(transpose(x))),w)
            for y,v in zip(basis,weights):
                # D_AB * {T_A,T_B}. Symmetry cancels the factor 1/2.
                a = transpose(add(mul(x,y),mul(y,x)))
                b = scale(mul(rep(x),rep(y)),w*v)
                if a and b:
                    contractions.append((a,b))
        check(c == scale(diag(*([1]*n)),casimir),label+" Casimir")
        for sigma in basis+[D]:
            out = {}
            for a,b in contractions:
                coef = tr(mul(a,sigma))
                if coef:
                    out = add(out,b,coef)
            check(out == scale(rep(sigma),factor),label+" gauge insertion")
            if sigma == D:
                ds[label] = out
        print(label,"gauge coefficient relative to generator",factor)
    q = pairs.index((0,3))
    e = pairs.index((3,4))
    vals = [ds["10"][q,q],ds["10"][e,e],ds["5bar"][0,0],ds["5bar"][3,3]]
    # Independent verification using SM Casimirs and broken generators.
    parts = [(Q(4,3),Q(3,4),Q(1,60),Q(18,5)),
             (0,0,Q(3,5),Q(18,5)),
             (Q(4,3),0,Q(1,15),Q(12,5)),
             (0,Q(3,4),Q(3,20),Q(12,5))]
    other = [2*u-3*v-y-(c-u-v-y)/2 for u,v,y,c in parts]
    check(vals == other, "broken Casimirs")
    check(vals[0]-vals[1]+vals[2]-vals[3] == 7, "weighted difference")
    print("Q, e, d, L",*[str(z) for z in vals])


def chiral():
    # T[basis], Hbar index, F index. Sigma is passed as a matrix.
    def components(rows):
        return {(t,a,b): v for t,r in enumerate(rows) for (a,b),v in r.items()}
    def samelegs(y,a,leg):
        out = {}
        for idx,v in y.items():
            for jdx,w in a.items():
                if all(j == k for i,(j,k) in enumerate(zip(idx,jdx)) if i != leg):
                    out = add(out,{(idx[leg],jdx[leg]):v*w})
        return out
    y = components(antisymmetric)
    gram = [0,0,0]
    for s,w in zip(basis,weights):
        a = components([mul(s,t) for t in antisymmetric])
        b = components([mul(t,transpose(s)) for t in antisymmetric])
        target = [ten(s),scale(transpose(s),4),scale(transpose(s),-1)]
        check([samelegs(y,a,k) for k in range(3)] == target, "chiral insertions")
        for k,(z,z1) in enumerate([(a,a),(a,b),(b,b)]):
            gram[k] += 2*w*sum(z.get((0,h,1),0)*z1.get((0,h,1),0) for h in N)
    check(gram == [Q(24,5),Q(-6,5),Q(9,5)], "quartic Gram")
    det = gram[0]*gram[2]-gram[1]**2
    check(det == Q(36,5) and gram[0]>0, "rank")
    print("Yukawa Gram",*[str(x) for x in gram],"determinant",det)


def adjoint():
    # Symmetric bilinear on traceless matrices by polarization.
    def comm(x,y):
        return add(mul(x,y),mul(y,x),-1)
    def value(s):
        total = {}
        for r,v in zip(basis,weights):
            for y,w in zip(basis,weights):
                a = transpose(add(mul(r,y),mul(y,r)))
                k = tr(mul(a,s))
                if k:
                    total = add(total,comm(r,comm(y,s)),v*w*k)
        return total
    for s in [D]+basis+[add(x,y) for x,y in combinations(basis,2)]:
        s2 = mul(s,s)
        traceless = add(s2,diag(*([1]*5)),-Q(tr(s2),5))
        check(value(s) == scale(traceless,Q(5,2)), "adjoint insertion")
    t2 = mul(D,D)
    check(tr(mul(t2,t2)) - Q(tr(t2)**2,5) == 30,"quartic witness")
    print("adjoint quadratic map 5/2, trace difference 30")


def family():
    # Formal cancellation treating Y, Ybar, A as algebraically independent.
    expr = {}
    for i,j,k,l in product(range(3),repeat=4):
        # barY_ij Y_ik barY_lk A_lj - barY_ij A_ik barY_lk Y_lj
        barred = tuple(sorted(((i,j),(l,k))))
        expr = add(expr,{(barred,(i,k),(l,j)):1})
        expr = add(expr,{(barred,(l,j),(i,k)):-1})
    check(not expr, "Y projection")
    y = diag(1,2,3)
    def matter(a):
        return add(mul(mul(y,transpose(y)),a),mul(a,mul(transpose(y),y)),-1)
    check(not matter(diag(1,2,4)), "diagonal")
    check(matter({(0,1):1}) == {(0,1):-3}, "off-diagonal")
    print("family projection and controls OK")


def gravity():
    gravity_vector = Q(137,60)-Q(1,5)
    chiral = 2*Q(1,120)+Q(1,40)
    vector = Q(1,10)+Q(1,40)
    q = gravity_vector + (24-1)*vector + (45+3+24+10)*chiral
    check(q == Q(67,8), "Einstein-Maxwell normalization")
    print("minimal gravity bubble coefficient",q)


if __name__ == "__main__":
    gauge()
    chiral()
    adjoint()
    family()
    gravity()
    ell = log(100)/(16*pi**2)
    print("illustrative relative squared-norm log", -14*ell*0.7**4*3/2435)
    print("U62 PASS")
