"""Numerical controls for gravity_clock.md. The continuum argument is analytic."""

import cmath
import math


def near(label, actual, expected, tolerance=1e-11):
    if abs(actual - expected) > tolerance:
        raise ValueError(f"{label}: {actual} vs {expected}")
    print(f"{label}: {actual:.10f}")


def aperture(nodes, amplitudes, energies, weights, center, time, radius):
    # Integral over a finite x interval, using the analytic sinc kernel.
    coefficients = [a*w*cmath.exp(1j*(k*center-e*time))
                    for k, a, e, w in zip(nodes, amplitudes, energies, weights)]
    total = 0.0
    for k, left in zip(nodes, coefficients):
        for j, right in zip(nodes, coefficients):
            angle = (k-j)*radius
            sinc = math.sin(angle)/angle if angle else 1
            total += (left*right.conjugate()).real*sinc
    return radius*total/math.pi


def main():
    n, radius, time = 64, 0.7, 15.0
    k = [1+(i+0.5)/n for i in range(n)]
    dk = [1/n]*n
    g = [math.sqrt(2)*math.sin(math.pi*(p-1)) for p in k]
    omega = [math.sqrt(p*p+1) for p in k]
    near("initial discrete norm", sum(a*a*w for a,w in zip(g,dk)), 1)
    def read(center, clock, energies):
        return aperture(k,g,energies,dk,center,clock,radius)
    initial = read(0,0,k)
    near("flat at translated aperture", read(time,time,k), initial)
    near("same lapse in clock with offset and rate", read(time,(35-5)/2,k),initial)
    centers = [time*(0.6+0.005*i) for i in range(81)]
    best = max(read(center,time,omega) for center in centers)
    if initial-best <= 0.00001:
        raise ValueError(f"rival mesh lost the finite-time contrast: {initial-best}")
    print(f"sampled rival deficit: {initial-best:.10f}")
    near("small lapse recovers initial",read(0,0.00001,omega),initial,1e-9)
    scale, shift, center = 2.3,-0.8,12.2
    target = read(center,time,omega)
    scaled_g = [math.sqrt(scale)*a*cmath.exp(-1j*p*shift/scale)
                for p,a in zip(k,g)]
    near("affine read transport",aperture([p/scale for p in k],scaled_g,omega,
         [w/scale for w in dk],scale*center+shift,time,scale*radius),target)

    # Discrete change of quadrature variables on the same quadrature nodes.
    j = [e-1 for e in omega]
    jac = [p/e for p,e in zip(k,omega)]
    dj = [w*s for w,s in zip(dk,jac)]
    transformed = [a/math.sqrt(s) for a,s in zip(g,jac)]
    near("spectral reparameterization norm",sum(a*a*w for a,w in zip(transformed,dj)),1)
    # The transported position-read kernel in j still uses k(j).
    transported_g = [a/math.sqrt(s) for a,s in zip(transformed,jac)]
    near("spectral map and physical aperture",aperture(k,transported_g,j,dj,
         center,time,radius),target)
    redefined = aperture(j,transformed,j,dj,center,time,radius)
    if abs(redefined-target) <= 0.01:
        raise ValueError("redefined canonical aperture escaped the adverse control")
    print(f"new j-Fourier aperture: {redefined:.10f}; physical aperture: {target:.10f}")


if __name__ == "__main__":
    main()
