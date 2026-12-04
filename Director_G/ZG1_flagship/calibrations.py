"""Known-answer calibrations for the G9 Hadamard walk with a linear position phase.

Convention: Fourier waves exp(ikx), right/left shifts, W = S H exp(-i Phi X).
Along the initial momentum characteristic k the s-th symbol is U(k-s Phi).
References: Cedzich et al., arXiv:1302.2081, equations (5)-(7); project
Z5-07 (corrected v2 revival phase) and Z5-08 at the revision below.
The products and their analytic k derivatives are computed independently here.
"""
import numpy as np

REVISION = "0c873bcb34be29202a2eb9267f102091a7619b53"
IDENTITY = np.eye(2, dtype=complex)
HADAMARD = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2.)
# Reported in Z5-07/z5_07_ray_bound_result.json. The original 20,000-point
# grid and finite differences were padded by 1e-4 relative, not interval-certified.
RAY_SUPS = dict(Y=0.7071774918646658, Y1=0.3936395217440114,
                Z=0.5000499999989875, Z1=0.56009029543214,
                P1=0.7071774918632344, P2=1.00010000011666)


def symbol(k):
    phase = np.exp(-1j*k)
    return np.stack((phase, phase.conj()), axis=-1)[..., None] * HADAMARD


def products(k, phi, steps):
    """Yield the time and the characteristic product with its exact-rule derivative."""
    product = np.broadcast_to(IDENTITY, k.shape+(2, 2))
    derivative = np.zeros_like(product)
    signs = np.array([[-1j], [1j]])
    for t in range(1, steps+1):
        step = symbol(k-t*phi)
        new = step @ product
        derivative = signs*new + step @ derivative
        product = new
        yield t, product, derivative


def revival():
    """Compute the full-period (even) or double-period (odd) norm on a uniform mesh."""
    rows = []
    for q in (2, 3, 4, 5, 6, 7, 8, 16, 32, 64):
        # Include all q-fold quarter-period extrema of the analytic dispersion.
        k = np.arange(64*q)*(2*np.pi/(64*q))
        steps = q if q % 2 == 0 else 2*q
        target_sign = -1 if q % 2 == 0 else 1
        for _, product, _ in products(k, 2*np.pi/q, steps):
            pass
        value = float(np.max(np.linalg.norm(product-target_sign*IDENTITY, ord=2, axis=(-2,-1))))
        reference = 2*2**(-q/(4 if q % 2 == 0 else 2))
        rows.append(dict(q=q, steps=steps, mesh=len(k), sign=target_sign,
                         measured=value, reference=reference, relative_error=abs(value/reference-1)))
    tolerance = 1e-6
    return dict(rows=rows, tolerance_relative=tolerance,
                passed=all(r["relative_error"] < tolerance for r in rows))


def ballistic():
    """RMS group speed per elementary step for one-site starts, using trace derivatives."""
    rows = []
    k = 2*np.pi*(0.5+np.arange(4096))/4096
    for q in (1, 3, 5, 7, 9):
        for _, product, derivative in products(k, 2*np.pi/q, q):
            pass
        # i^{-q} compensates the G9 global phase, giving determinant +1.
        factor = 0.5*(1j)**(-q)
        cosine = (factor*product.trace(axis1=-2, axis2=-1)).real
        slope = (factor*derivative.trace(axis1=-2, axis2=-1)).real
        speed2 = np.mean(slope**2/(q*q*(1-cosine**2)))
        # Rationalized form of 1-sqrt(1-2^{-q}) avoids cancellation.
        a2 = 2.**(-q)
        reference = a2/(1+np.sqrt(1-a2))
        rows.append(dict(q=q, rms_speed=float(np.sqrt(speed2)), rms_reference=float(np.sqrt(reference)),
                         squared_speed_error=float(abs(speed2-reference))))
    tolerance = 1e-10
    return dict(rows=rows, mesh=len(k), tolerance_squared_speed=tolerance,
                passed=all(r["squared_speed_error"] < tolerance for r in rows))


def ray():
    """Compare the displacement i Pi* dPi/dk with the Z5-07 band-ray expression."""
    k = np.linspace(0, 2*np.pi, 48, endpoint=False)+0.0137
    omega = np.arcsin(np.sin(k)/np.sqrt(2.))
    plus, minus = np.exp(-1j*omega), -np.exp(1j*omega)
    proj = (symbol(k)-minus[:,None,None]*IDENTITY)/(plus-minus)[:,None,None]
    axis = 2*proj-IDENTITY
    sups = RAY_SUPS
    rows = []
    for q in (0, 64, 128, 256, 512, 1024):
        phi = 2*np.pi/q if q else 0.
        steps = q or 512
        speed_sum = np.zeros_like(k)
        cumulative = np.zeros_like(k)
        highest = 0.
        min_margin = np.inf
        for t, product, derivative in products(k, phi, steps):
            cs = np.cos(k-t*phi)
            speed = cs/np.sqrt(1+cs**2)
            speed_sum += speed
            displacement = 1j * product.conj().swapaxes(-2,-1) @ derivative
            error = np.linalg.norm(displacement-speed_sum[:,None,None]*axis, ord=2, axis=(-2,-1))
            prior = t-1
            drift = 0. if prior == 0 else phi*(2*sups["Z"]+(prior-1)*phi*sups["Z1"])+prior*phi**2*sups["P2"]/2
            cumulative += 2*abs(speed)*(drift+phi*sups["P1"])
            bound = 2*sups["Y"]+(t-1)*phi*sups["Y1"]+cumulative
            min_margin = min(min_margin, float(min(bound-error)))
            highest = max(highest, float(max(error)))
        rows.append(dict(period=q or None, field=float(phi), steps=steps,
                         max_remainder=highest, min_bound_minus_remainder=min_margin,
                         final_bound_range=[float(min(bound)), float(max(bound))]))
    tolerance = 1e-9
    return dict(rows=rows, mesh=len(k), k_offset=0.0137, sups=RAY_SUPS.copy(),
                comparison="Pointwise theoretical expression evaluated with Z5-07 padded numerical suprema",
                tolerance_absolute=tolerance, passed=all(r["min_bound_minus_remainder"] >= -tolerance for r in rows))


def run():
    """Run the three deterministic calibration layers; all returned values are JSON safe."""
    layers = dict(revival=revival(), ballistic=ballistic(), ray=ray())
    return dict(source_revision=REVISION, primary_source="https://arxiv.org/pdf/1302.2081",
                numpy=np.__version__, passed=all(v["passed"] for v in layers.values()), **layers)


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2, allow_nan=False))
    raise SystemExit(0 if report["passed"] else 1)
