# Reading mechanical displacement from interference on the signed walk

The [uniform-force phase comparison](fall_and_phase.md) used smooth single-band dynamics and externally supplied recoil pulses. The [two-rail signed walk](../Signed_walk_and_weak_field.md) instead has an exact finite-clock comparison. A discrete Fourier sum of two-arm fringe readings recovers the second difference of mean position, including interband motion. A second fringe setting on the same source distinguishes coherent rail mixing from a definite trajectory with a passive phase tag.

## One carrier and two reads

Use the line, integer position X, right and left rails, the Hadamard coin, and the departure sheet increment x on M sheets. Prepare the oriented conjugate-character plane of order M, using the convention that T acts as exp(−ih), h=2π/M. Let W be n forced ticks. Each tick has exactly the original free wiring and departure gain. A coherent binary arm label also controls an extra sheet increment −jx at the designated pulse times. In this plane it gives D(q)=exp(iqX), q=2πj/M. Sheet order divisible by four permits a quarter-cycle reference for the imaginary quadrature. A relative quarter turn followed by a balanced arm recombination and a binary read suffices, with reference sign fixed in calibration. A rail-blind, sheet-blind position read on independently repeated launches gives the mean position at 0, n and 2n. All positions use the same lattice pitch; n uses the same tick as the fringe read.

For two histories A=W D(−q) W D(q) and B=D(−q) W D(q) W, the fringe is G(q)=⟨B†A⟩ in the incident state. In particular G(0)=1. Write X₀=X, X₁=W†XW, X₂=(W²)†XW². Differentiation at zero gives

    G′(0)/i = ⟨X₂−2X₁+X₀⟩ = d.

Indeed, after removing W² on the left the two arm derivatives are i(X₀−X₁) and i(X₁−X₂). Finite support makes the differentiation immediate. This equality concerns ensemble means. Neither projection onto a band nor small force, ballistic propagation, a classical trajectory, or a single-packet localization limit is needed.

A finite number of allowed settings suffices. A path in A picks up the negative of its first n-tick displacement times q; a path in B picks up the negative of its last n-tick displacement times q. Each displacement lies between −n and n and has parity n. Their cross term has frequency l even, |l|≤2n. For M>4n no two such frequencies alias in the M-point Fourier sum. With qⱼ=2πj/M, recover

    cₗ = (1/M) Σⱼ G(qⱼ) exp(−ilqⱼ),     d = Σₗ l cₗ.

This is an exact finite read in the limit of known quadrature probabilities. The cₗ can be complex. If every complex fringe estimate has absolute error at most ε, discrete Parseval and Cauchy–Schwarz bound the error in d by ε√[Σₗ l²]. Count accepted sources for both quadratures at each chosen setting and failures on the original launch denominator. A drifting source across settings breaks the shared-state premise. Losing rank at a smaller M can matter: a sine at the frequency M/2 vanishes at every sampled point despite its nonzero slope. The sampling condition is sufficient, with no claim of necessity for every source.

## A two-tick force response and a trajectory rival

Prepare right rail with spatial amplitude (|0⟩+i|2⟩)/√2. This coherent relative phase is part of the source calibration and can be encoded by a path-controlled quarter-cycle shift. The two launched positions share parity. Set n=1. After the first tick the coincident rail amplitudes at x=1 are 1/2 and i exp(−2ih)/2. The other two amplitudes occupy separate sites. The first mean step vanishes. The second has mean sin(2h)/2, from the rail interference at x=1. Thus d=sin(2h)/2 changes sign on reversing the departure gain. An incoherent launch mixture with the same initial position and rail populations gives zero.

Let σₓ, σᵧ, σ_z denote Pauli matrices on the rail ordered (right,left). Write C=cos q, S=sin q. The two-tick fringe after pulling both tags into the first-tick rail state is the expectation of exp(iqσₓ) exp(−iqσ_z). The second outgoing tag contributes H†σ_zH=σₓ, while the first displacement is the incoming rail at that mixing. Here the three rail means are sin(2h)/2, cos(2h)/2 and 0. Hence

    G(q) = C² + (i/2)[CS sin(2h) − S² cos(2h)].

The odd imaginary part gives the same mechanical d at zero recoil. The even imaginary part tests a different premise. If a definite nearest-neighbour path merely accumulates the prescribed passive tags and the pointer reads its complex phase with a calibrated reference, its two one-tick displacements differ by an even integer. At q=π/2 every such classical phasor is real, whatever the path probabilities. For M=16 and positive unit departure gain the coherent model instead gives G(π/2)=−i√2/4. This requires the measured imaginary quadrature and its reference. A hidden device free to disturb paths or rotate the read phase depending on recoil is outside that comparator. Matching the small-recoil mechanical identity alone cannot distinguish these pictures.

The [finite pulse replay](check_walk_accelerometer.py) propagates both arms including rails. It compares the closed two-tick formula with both field signs and recovers d from 32 discrete settings for n=1,3,7. The check operates in the exact character reduction. It supplies no new experimental data.

## Remaining physical decisions

The flight uses the original walk, but the added arm routing, controlled signed pulse slopes, quarter-phase reference, prepared sheet plane, and coherent two-site source require instruments. On an unselected sharp sheet different characters see different recoil and reference angles. Classical position units, external recoil and the identification of a tick with laboratory time remain open. This result links quantum and mechanical records on a specified carrier and gives a finite adverse test. It does not derive the pointer law, inertial mass, field equation, or gravity.
