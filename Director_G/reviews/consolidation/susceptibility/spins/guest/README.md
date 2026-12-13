# Emission into a prepared two-spin wave

The probe begins excited and the degenerate pair begins in |a>=c|10>+s|01>, with c=cos θ, s=sin θ. The resonant exchange interaction lowers the probe while raising a target spin in profile b=(−s,c), together with the Hermitian conjugate. Normalize b to one and use pulse area κτ. The matrix elements of the target raising operator from |10> and |01> into |11> are c and −s respectively, since the already excited spin cannot be raised again. In the ordered two-excitation sector |e,10>,|e,01>,|g,11>, the dimensionless Hamiltonian is therefore

    [ 0   0   c ]
    [ 0   0  −s ]
    [ c  −s   0 ].

The return bright vector is c|e,10>−s|e,01> and the perpendicular dark vector is s|e,10>+c|e,01>. The initial bright amplitude is c²−s². The de-excitation probability is cos²(2θ) sin²(κτ), giving values 1, 1/2 and 0 at θ=0,π/8,π/4 for the plotted π/2 pulse. In a short-time expansion the coefficient of (κτ)² is cos²(2θ); the ordinary second derivative with respect to time at zero is twice that coefficient times κ². This observable concerns stimulated exchange into two saturable spins under normalized, phase-calibrated couplings.

The PCP-OS guest integrates the three real evolution equations for amplitudes (x,y,−iz) at 64 and 128 fourth-order Runge–Kutta steps per pulse, with fixed-point trigonometric input and dynamics. It records |z|² and the total norm for all 41 angles. reference.py instead constructs the full 8×8 tensor-product Hamiltonian, diagonalizes it, and sums over all probe-ground outcomes. observations.csv contains integer parts per million, with θ=angle_index × π/160. Readout indices 0,1 are probabilities at 64,128 steps; indices 2,3 are the corresponding norms. Run python check.py with NumPy installed. spin_emission.svg was rendered inside the measured guest.
