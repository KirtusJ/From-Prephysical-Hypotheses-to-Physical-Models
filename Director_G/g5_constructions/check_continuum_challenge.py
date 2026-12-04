"""Free packet checks on the length-2pi circle; standard library, no plotting."""
import cmath
import math


def check(order, exponent, constant, time=2.0):
    a = 2*math.pi/order
    h = (a/constant)**(1/exponent)
    center = 1/h
    radius = 9/math.sqrt(h)
    modes = range(math.floor(center-radius), math.ceil(center+radius)+1)
    if min(modes) <= -order//2 or max(modes) >= order//2:
        raise ValueError("packet not resolved")
    coeff = {k:math.exp(-h*(k-center)**2/4) for k in modes}
    norm = sum(v*v for v in coeff.values())
    for k in modes:
        coeff[k] /= math.sqrt(norm)
    def lattice(k):
        return 2*(h/a*math.sin(a*k/2))**2
    def continuum(k):
        return (h*k)**2/2
    overlap = sum(v*v*cmath.exp(1j*time*(lattice(k)-continuum(k))/h)
                  for k,v in coeff.items())
    def position_character(energy):
        return sum(v*coeff.get(k+1,0)*cmath.exp(1j*time*(energy(k+1)-energy(k))/h)
                   for k,v in coeff.items())
    return h,abs(overlap),position_character(lattice),position_character(continuum)


if __name__ == '__main__':
    for power,C in [(1.25,2.),(1.,1.)]:
        h,fidelity,lat,cont = check(2**19,power,C)
        if power > 1:
            target = math.exp(-0.5*(2*C*C/6)**2)
            if abs(fidelity-target) > 0.025 or abs(lat-cont) > 0.03:
                raise ValueError("free ray limit")
        elif abs(lat-cmath.exp(2j*math.sin(1))) > .002 or abs(cont-cmath.exp(2j)) > .002:
            raise ValueError("free fixed-resolution limit")
        print(f"a={C} h^{power}, h={h:.6g}: |overlap|={fidelity:.6f}, "
              f"|position-character difference|={abs(lat-cont):.6f}")
