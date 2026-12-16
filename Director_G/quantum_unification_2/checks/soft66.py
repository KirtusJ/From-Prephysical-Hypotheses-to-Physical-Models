"""Change from the mass signs used by A4 to those of the real gauge vertex.
Applies to the supplied reduced, zero-kinetic-deformation system with real
parameters. Only call once on each private copy of the archived equations.
"""

def install(model):
    loop=model["LOOP"]
    # Signed coefficients N are in the +Delta b B convention.  The equations
    # used for the soft evolution and the real-vertex matching use M = -N.
    _unif_soft, _mssm_soft = model["unif_soft"], model["mssm_soft"]

    def signed_high(z, radiative):
        slopes=list(_unif_soft(z,radiative))
        if radiative:
            r=-3*loop*z[0]*z[0]  # original G*N5/m
            # A_t, A_H, A_Sigma, B_Sigma. The scalar equations use squares.
            for i,a in enumerate((192,196,300,200)):
                slopes[10+i] -= 2*a*r/5
        return tuple(slopes)

    def signed_low(z, coeff, order):
        return _mssm_soft(z,tuple(-c for c in coeff),order)

    model.update(unif_soft=signed_high,mssm_soft=signed_low)

    _top,_quartic=model["top_terms"],model["quartic"]

    def top(v,t,sf,mu,ma,n1,n2,n3,at):
        return _top(v,t,sf,mu,ma,-n1,-n2,-n3,at)

    def quartic(v,t,sf,mu,ma,n1,n2,qcd,at):
        return _quartic(v,t,sf,mu,ma,-n1,-n2,qcd,at)

    model.update(top_terms=top,quartic=quartic)
