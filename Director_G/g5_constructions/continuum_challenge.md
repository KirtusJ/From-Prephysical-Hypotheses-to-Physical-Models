# One circle, three notions of agreement

On a circle of length 2π, a freely evolved packet can acquire an order-one phase error while every position probability still agrees asymptotically. It can also acquire an order-one *ray* error while fixed-resolution positions converge to the same Newtonian trajectory. These distinctions matter for the finite-difference kinetic energy and for the strength of any continuum identification claim.

## The projected norm estimate and its moment requirement

Set a=2π/N and write h for ħ, with 0<h≤1. Use N contiguous centered Fourier representatives K and the isometry between their Fourier coefficients and normalized lattice amplitudes. Let P project onto K, p=−ih∂ₓ, and H=p²/2+V. Assume V is real, with Fourier coefficients supported on |j|≤b for a fixed b. The lattice kinetic multiplier at momentum z=hk is

    E_a(z)=(1−cos(az/h))/(a/h)².

In the projected continuum equation the residual in the kinetic term has norm at most a²||p⁴ψ||/(24h²), by the cosine remainder. For the potential, wrapping a retained mode can differ from its Galerkin shift only within b sites of the cutoff. The term PV(I−P)ψ is supported by omitted modes near the same cutoff. Each shift on either strip is a contraction. For a(b+1)≤π/2 all these source modes satisfy |hk|≥πh/(2a). Thus the total potential residual has norm at most 2Σ|Vⱼ| (2a/(πh))⁴ ||p⁴ψ||. The projected and lattice norms use the same Fourier normalization. Unitary Duhamel gives, on 0≤t≤T, the initial projected-state mismatch plus

    T sup||p⁴ψ(t)|| [ a²/(24h³) + 2Σ|Vⱼ|(2/π)⁴ a⁴/h⁵ ].

This comparison uses the projection of the *evolved* continuum solution. If starting from the autonomous continuum Galerkin propagator, the external-tail term is absent. A normalized projected initial state can be used by including its normalization mismatch. Smooth V propagates uniform initial fourth semiclassical Sobolev bounds on bounded times: commute pʲ, 1≤j≤4, through V, divide by h and bound the resulting finite sum of V derivatives times lower powers of p. Each coefficient carries a nonnegative power of h. The bound on ||p⁴ψ||² is an eighth ordinary momentum moment.

A bound only on ⟨p⁴⟩ cannot supply the displayed rate. In the free model set a=h² (choose h=√(2π/N)). Put amplitude of order h¹ᐟ² on a Fourier mode k nearest h⁻⁵ᐟ⁴ and the remaining amplitude on mode zero, normalizing exactly. The high momentum is h⁻¹ᐟ⁴(1+o(1)), so ⟨p⁴⟩ stays bounded. This mode lies inside the Fourier window. Its free phase defect tends to −t/24 in the energy-difference convention t(E_a−p²/2)/h. For fixed t with e^(−it/24)≠1 the vector error is of order √h while the proposed bound would be O(h).

## Direct Newtonian position bound on the same finite carrier

Use Uψ(x)=e^(ix)ψ(x), Wψ(x)=ψ(x+a), ε=a/h, and let ψ evolve under the specified lattice Hamiltonian H_a=(I−Re W)/ε²+V(X). Take the unit-mass classical circle flow q'=p, p'=−V'(q). Set u=e^(iq), w=e^(iεp) and

    B=||(U−u)ψ||,     A=||(W−w)ψ||/ε.

The Weyl relation WU=e^(ia)UW gives (i/h)[H_a,U]=U times

    i (sin a/a) Im(W)/ε + i (1−cos a) Re(W)/(h ε²).

Here Im(W)=(W−W*)/(2i). For any scalar unit modulus w, ||(W*−conj(w))ψ||=||(W−w)ψ||. The first term differs from ip on the state by at most A + ε²|p|³/6 + a²|p|/6; the second has norm ≤h/2. Comparing to u'=ipu yields the upper rate of change

    B' ≤ A+|p|B + ε²|p|³/6 + a²|p|/6 + h/2.

The potential commutator is (i/h)[H_a,W]=−iε [(V(X+a)−V(X))/a] W. The difference quotient equals V'(X) with uniform error ≤a||V''||∞/2. Also |V'(x)−V'(q)| ≤ L|e^(ix)−u| for L=Σ j²|Vⱼ|. Split V'(X)W−V'(q)w as V'(X)(W−w)+(V'(X)−V'(q))w. Hence

    A' ≤ ε||V'||∞ A + LB + a||V''||∞/2.

Both norm derivatives can be read as upper right derivatives, applying Duhamel to (observable minus moving scalar)ψ. For ε≤1 and |p(0)| bounded, Gronwall bounds A+B uniformly on [0,T] by C_T[A(0)+B(0)+h+a+a²+ε²]. In particular a=o(h) suffices for this classical conclusion. The proof never compares absolute wavefunction phases.

For a concrete common preparation take Fourier amplitudes proportional to exp(−(hk−p₀)²/(4h)) exp(−ikq₀), projected and normalized on K for the lattice. If a=o(h), the omitted Gaussian tails are exponentially small for fixed p₀. The second moment about p₀ is O(h); |e^(iεz)−e^(iεp₀)|≤ε|z−p₀| gives A(0)=O(√h). The squared norm of neighboring-coefficient differences in k is O(h) by the Gaussian derivative estimate, giving B(0)=O(√h). For the continuum state the corresponding pair of deviations is B and ||(p−p(t))ψ||. The commutators (i/h)[H,U]=iU(p+h/2) and (i/h)[H,p]=−V'(X) give the same finite-time localization, now with error O_T(√h). This identifies a shared limiting position ray for both carriers. Any fixed chord-Lipschitz position response f differs in mean from f(q(t)) by at most Lip(f)B. A fixed window whose boundary is distance d>0 in chord metric from q(t) has wrong-side probability at most B²/d². No conclusion for a discontinuity at the moving packet center follows from this estimate.

## Explicit free boundaries

Take p₀=1, V=0 and the same Gaussian, so (hk−p₀)/√h tends in distribution to Z of unit normal law. Choose a sequence h=(a/C)^(1/γ) to realize a=C h^γ exactly. Free lattice and continuum evolutions commute in Fourier space. At γ=3/2, the phase defect t(E_a−p²/2)/h tends on the packet to the constant −tC²p₀⁴/24. The full vector can fail to converge while its overlap modulus tends to one.

At γ=5/4, subtract the *exact* phase defect at p₀. Taylor expansion of the symbol gives the residual phase −tC²p₀³ Z/6 in distribution: its derivative contributes the linear term, the second-order variation on each bounded Z interval tends to zero, and the Gaussian controls the tails. Thus the limiting overlap modulus is exp(−(tC²p₀³/6)²/2), strictly below one for t≠0. The preceding localization bound still makes the two fixed-resolution position records agree asymptotically.

Finally a/h→c>0 permits a fixed-resolution failure. Choose 0<cp₀<π, with the packet away from the grid cutoff. For the free lattice, evaluating the first position character uses the phase t[E_a(h(k+1))−E_a(hk)]/h, which tends in probability to t sin(cp₀)/c. Its adjacent-coefficient weights sum to one in the limit. For q₀=0 the character therefore tends to exp(it sin(cp₀)/c); for the continuum it tends to exp(itp₀). The limiting velocities differ even with no Fourier aliasing. Choose a time at which the circle points differ. Unit-modulus limiting position characters imply concentration at the two distinct points, and fixed disjoint windows separate the preparations. The symbol, accessible measurements, input state and potential are supplied; this calculation gives a continuum correspondence for this family and leaves physical identification open.

The [small free checker](check_continuum_challenge.py) evaluates the overlap and first position character, truncating the Gaussian at nine standard deviations. Its floating-point values illustrate the analytic limits. A second reader of the same model family independently found the two packet phase scales and the group-velocity obstruction.
