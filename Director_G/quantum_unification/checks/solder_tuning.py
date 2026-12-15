"""Q18.2. Independent contractions in coordinates, with exact arithmetic."""
from itertools import combinations, combinations_with_replacement
from sympy import Matrix, eye, diag, I, symbols, expand


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def axial():
    e, b, t, u, v, w = symbols("e b t u v w", real=True)
    T = I*Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    P = diag(0,0,1)
    K = Matrix([[0,-v,0],[v,0,-u],[0,u,0]])
    A = eye(3)+b*T+t*e**2*P
    B = eye(3)+b*T-t*b**2*P
    D = e*T-t*e*b*P
    Z = w**2*A+w*(K*D-D*K)+K*B*K
    c = w**2-u**2-v**2
    goal = w**2*c*((1-b**2)*(1+t*e**2)*(w**2-v**2) -
                   (1+e**2)*(1-t*b**2)*u**2)
    need(expand(Z.det()-goal)==0, "axial polynomial")
    r = Matrix([u,-I*b*u,v-I*e*w])
    need((Z.subs(t,1)-c*(eye(3)+b*T)-r*r.adjoint()).applyfunc(expand).is_zero_matrix,
         "rank on the nonzero null cone")
    # The sign of the mixed term matters when electric and magnetic fields coexist.
    wrong = Z.subs(t,1) - 2*w*(-e*b)*(K*P-P*K)
    need(expand(wrong.det()-goal.subs(t,1))!=0, "mixed sign mutation")


def inspect():
    # Three internal directions embedded in ten. F has upper indices.
    m, g = 11, 1
    eta = [-1,1,1,1]
    base = diag(*(eta*3))
    total = bad = singular = 0
    for mode in range(4):
        F = Matrix.zeros(12,12)
        for ij,(i,j) in enumerate(combinations(range(3),2)):
            for mn,(a,b) in enumerate(combinations(range(4),2)):
                val = (0, int(ij==0 and mn==3), (3*ij+mn**2+ij*mn)%5-2,
                       m*int(ij==0 and mn==3))[mode]
                F[4*i+a,4*j+b] = F[4*j+b,4*i+a] = val
                F[4*i+b,4*j+a] = F[4*j+a,4*i+b] = -val
        if mode==2:
            c = [Matrix(3,3,lambda i,j: F[4*i+a,4*j+b])
                 for a,b in combinations(range(4),2)]
            need(any(x*y!=y*x for x,y in combinations(c,2)), "commuting fixture")
        D = m*base+g*F
        need((D.rank()<12)==(mode==3), "singularity")
        terms = [(i,a,j,b,int(F[4*i+a,4*j+b])) for i in range(3) for j in range(3)
                 for a in range(4) for b in range(4) if F[4*i+a,4*j+b]]
        for n in ((-1,0,0,0),(0,1,1,1),(-1,1,0,0),(-5,0,3,4)):
            s = sum(z*z*k for z,k in zip(n,eta))
            N = diag(Matrix(n), Matrix(n), Matrix(n))
            need(N.T*D*N==m*s*eye(3),"skew contraction")
            Z = m*s*D-D*N*N.T*D
            need(Z*N==Matrix.zeros(12,3), "redundant parameter")
            if mode!=3:
                need(Z.rank()==(9 if s else 3), "kernel dimension")
            elif s:
                need(Z.rank()<9,"singular non-null kernel")
                singular += 1
            for p,q in combinations_with_replacement(range(12),2):
                a = [int(k==p or k==q) for k in range(12)]
                B = [[[n[r]*a[4*i+l]-n[l]*a[4*i+r] for l in range(4)]
                      for r in range(4)] for i in range(3)]
                mass = sum(eta[r]*eta[l]*x*x for block in B
                           for r,row in enumerate(block) for l,x in enumerate(row))
                cross = 0
                normal = [0]*3
                for i,r,j,l,f in terms:
                    cross += f*sum(eta[k]*B[i][r][k]*B[j][l][k] for k in range(4))
                    normal[i] += f*B[j][r][l]
                correction = g*g*sum(x*x for x in normal)
                lhs = -2*m*m*mass-4*m*g*cross+correction
                # a has one or two unit entries. Evaluate the independent matrix form.
                rhs = -4*(Z[p,p] if p==q else Z[p,p]+Z[q,q]+2*Z[p,q])
                need(lhs==rhs, ("contraction",mode,n,p,q))
                bad += int(lhs-correction!=rhs)
                total += 1
    need(total==1248 and bad>0 and singular==2, "control coverage")
    return total,bad,singular


if __name__ == "__main__":
    axial()
    a,b,c = inspect()
    print("PASS Q18.2 axial determinants and mixed sign,",a,"contractions,",
          b,"untuned differences,",c,"singular non-null controls")
