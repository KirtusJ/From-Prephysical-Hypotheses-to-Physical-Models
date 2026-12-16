"""Direct 80-digit check of Q30 examples. Decimal precision is not a data error bar."""
from decimal import Decimal as N, localcontext

def need(b, note):
    if not b:
        raise RuntimeError(note)


def solve(matrix):
    # Three equations, three unknowns. The fixed pivot order is specific to the model.
    a = [row[:] for row in matrix]
    for j in range(len(a)):
        pivot = a[j][j]
        need(pivot != 0, "singular")
        a[j] = [v / pivot for v in a[j]]
        for k in range(len(a)):
            if k != j:
                coef = a[k][j]
                a[k] = [u - coef*v for u, v in zip(a[k], a[j])]
    return [row[-1] for row in a]


def verify():
    pi2 = N("6.283185307179586476925286766559005768394338798750211641949889184615632812572418")
    a, s, g = map(N, ("127.930", "0.23122", "0.1180"))
    A = [3*a*(1-s)/5, a*s, 1/g]
    sm = [N(41)/10, -N(19)/6, N(-7)]
    susy = [N(6), N(0), N(-3)]
    d = [N(3)/5, N(1), N(0)]
    t = [N(2)/5, N(0), N(1)]
    u = (N(1000)/N("91.188")).ln()/pi2
    sign = [-1,1,-1]
    after = [w-k*u for w,k in zip(A,sm)]
    # Find the equal-mass endpoint from the three absolute couplings.
    def boundary(n, m):
        return solve([[N(1), susy[i]+n*d[i]+m*t[i], N(sign[i]), after[i]]
                      for i in range(3)])
    _, _, stop = boundary(2,3)
    _, _, one = boundary(1,0)
    need(abs(one-N("0.17535")) < N("0.000005"), "one-pair cost")
    need(abs(stop-N("4.30970")) < N("0.000005"), "equal mass cost")
    targets = [
        ("0", "3.3520", "1.402e9", "1.208e16"),
        ("0.1", "3.2742", "8.600e8", "1.342e16"),
        ("0.25", "3.1575", "4.132e8", "1.570e16"),
        ("0.5", "2.9631", "1.218e8", "2.040e16"),
        ("1", "2.5742", "1.058e7", "3.443e16"),
        ("2", "1.7964", "7.980e4", "9.811e16"),
        (stop, "0", "1", "1.102e18")]
    for j,(corr, hh, rr, mm) in enumerate(targets):
        r = N(corr)
        # Unknowns are the common inverse coupling, total log and triplet log.
        mat = [[N(1), susy[i]+2*d[i], 3*t[i], after[i]-sign[i]*r]
               for i in range(3)]
        G, v, tau = solve(mat)
        need(G > 0 and v > 0 and 0 <= tau <= v+N("1e-70"), "inadmissible spectrum")
        need(all(abs(sum(q*w for q,w in zip(row,[G,v,tau]))-row[3]) < N("1e-70")
                 for row in mat), "absolute equations")
        h = v-tau
        if not j:
            h0 = h
            need(abs(G-N("21.199")) < N("0.0005"), "inverse coupling")
            need(abs(tau-N("1.442189")) < N("0.0000005"), "triplet log")
        need(abs(h-h0+7*r/9) < N("1e-70"), "slope")
        actual = [h,(pi2*h).exp(),1000*(pi2*v).exp()]
        for w,ref in zip(actual,[hh,rr,mm]):
            ref = N(ref)
            tol = N(1).scaleb(ref.as_tuple().exponent)/2 if ref > 1 else N("1e-70")
            need(abs(w-ref) < tol, (j,w,ref))
    # Triplets at MU, weak pair 1 at MS, independent weak interval in position 3.
    mat = [[N(1), susy[i]+d[i], d[i], after[i]] for i in range(3)]
    G, v, d2 = solve(mat)
    need(0 < d2 < v and G > 0, "second ratio intervals")
    need(abs((pi2*d2).exp()-N("18.88")) < N("0.005"), "second ratio")
    need(abs(1000*(pi2*(v-d2)).exp()-N("6.40e14")) < N("5e11"), "second mass")
    # Add a shift to the weak prediction, all triplets and second doublet at MU.
    _, _, e2 = solve([[N(1), susy[i]+d[i], N(i==1), after[i]] for i in range(3)])
    need(abs(e2 - 3*d2/4) < N("1e-70") and e2 > 0, "sign convention")
    print("PASS Q30 reference point, two correction costs and seven three-coupling solutions")


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 80
        verify()
