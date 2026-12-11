"""Independent checks for Review 02. Run with Python and SymPy."""

import sympy as sp


def uniaxial_wave_modes():
    x, y, z, omega = sp.symbols("kx ky kz omega", real=True)
    k = sp.Matrix([x, y, z])
    eps = sp.diag(4, 9, 9)
    # Fourier's law of induction eliminates B for omega != 0, with mu_r=1.
    wave = k * k.T - k.dot(k) * sp.eye(3) + omega**2 * eps
    ordinary = 9 * omega**2 - k.dot(k)
    extraordinary = 36 * omega**2 - 4*x**2 - 9*(y**2 + z**2)
    assert sp.expand(wave.det() - omega**2 * ordinary * extraordinary) == 0
    axes = {name: sp.eye(3)[:, j] for j, name in enumerate("xyz")}
    for direction, pol, speed in [
        ("z", "x", sp.Rational(1, 2)),
        ("z", "y", sp.Rational(1, 3)),
        ("x", "y", sp.Rational(1, 3)),
        ("x", "z", sp.Rational(1, 3)),
    ]:
        k0, e0 = axes[direction], axes[pol]
        at = dict(zip(k, k0)) | {omega: speed}
        assert wave.subs(at) * e0 == sp.zeros(3, 1)
        assert k0.dot(eps * e0) == 0
    print("Plane-wave determinant factors:", ordinary, ";", extraordinary)


def response_and_storage():
    omega = sp.symbols("omega", real=True)
    half = sp.Rational(1, 2)
    oscillators = [(1, half), (4, half), (1, 2)]
    chi = [1/(1 - mass*omega**2 - sp.I*damping*omega) for mass, damping in oscillators]
    assert [f.subs(omega, 0) for f in chi] == [1, 1, 1]
    at_one = [sp.expand_complex(f.subs(omega, 1)).simplify() for f in chi]
    assert at_one == [2*sp.I, (-12+2*sp.I)/37, sp.I/2]
    print("Driven susceptibility at omega=1:", at_one)

    materials = [1/(2-omega**2), 3/(4-omega**2)]
    assert [f.subs(omega, 1) for f in materials] == [1, 1]
    coefficients = [sp.diff(omega*(1+f), omega).subs(omega, 1) for f in materials]
    assert coefficients == [4, sp.Rational(8, 3)]
    print("Electric energy coefficients, equal chi(1):", coefficients)


def maxwell_stress():
    electric = sp.Matrix(sp.symbols("Ex Ey Ez", real=True))
    magnetic = sp.Matrix(sp.symbols("Bx By Bz", real=True))
    esq, bsq = electric.dot(electric), magnetic.dot(magnetic)
    energy = (esq + bsq)/2
    stress = energy * sp.eye(3) - electric*electric.T - magnetic*magnetic.T
    traceless = stress - sp.eye(3)*energy/3
    norm_squared = sum(component**2 for component in traceless)
    rhs = 2*energy**2/3 + (esq-bsq)**2/2 + 2*electric.dot(magnetic)**2
    assert sp.expand(norm_squared-rhs) == 0
    print("The Maxwell stress polynomial verifies identically for six real field components.")


def impedance_control():
    # Independent extension: ideal half spaces, fixed frequency, incidence from vacuum.
    media = [(2, 2), (4, 1)]
    values = []
    for eps, mu in media:
        speed = 1/sp.sqrt(eps*mu)
        impedance = sp.sqrt(sp.Rational(mu, eps))
        # Continuity of tangential E and H gives 1+r=t and 1-r=t/Z.
        reflected, transmitted = sp.symbols("r t", real=True)
        sol = sp.solve([1+reflected-transmitted, 1-reflected-transmitted/impedance],
                       [reflected, transmitted])
        values.append((speed, sol[reflected]**2))
    assert values == [(sp.Rational(1, 2), 0), (sp.Rational(1, 2), sp.Rational(1, 9))]
    print("Matched phase speeds and power reflectances:", values)


if __name__ == "__main__":
    uniaxial_wave_modes()
    response_and_storage()
    maxwell_stress()
    impedance_control()
