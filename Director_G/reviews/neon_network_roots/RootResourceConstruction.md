# Finite fourth-root network analyzer with degree two

The finite balanced schedule below gives the unconditional score (34677/4096)
(8.466064453125). Its only local primitives are real Hadamards and monomials
with nonzero entries among 1, -1, i, -i. Classical inputs choose the local
settings. The two sources start independently in sharp computational states.
The network uses the complex tensor product, two Bell pairs, Alice's Pauli
measurements and Bob's Bell measurement. These source and measurement circuits
use only H and fourth-root monomials. Every recorded launch contributes.

## Prepare and amplify

Use one resource qubit q and three path qubits, initially all zero. Apply H to
each of the four qubits separately. With the path states numbered 0 through 7,
multiply the q=0 branch by -1 only on path 7. On the q=1 branch multiply
paths 4 through 7 by i. Apply H again to each path bit. Call the resulting
unitary U, state psi, and let P select path 0, whatever the resource qubit.
The two selected amplitudes are (6,4+4i)/(8 sqrt(2)). Thus
the unamplified success probability is p=17/32. The unit conditional
success state is (3,2+2i)/sqrt(17), with Bloch vector (12,12,1)/17.

For a projector Q write S_Q = I + (i-1)Q. Apply S_P and then
S_psi = U S_0 U^dagger; S_0 multiplies the joint all-zero basis state by i.
The second transformation has the displayed finite implementation. The failure
component becomes i(1-2p)(I-P)psi. The success component stays parallel to
P psi. This follows by inserting <psi|S_P|psi>=1+(i-1)p. Consequently the
failure probability is (1-p)(1-2p)^2 = 15/8192. Prepare another qubit in
|+> and use a reversible controlled swap to choose the original resource when
the flag is zero and the fallback otherwise. The complete retained flag is
orthogonal across these outcomes. Its partial trace gives a normalized resource
mixture, with the targeted state weighted by 8177/8192.

## Inject and read

Apply CNOT from the data qubit to the chosen resource, then controlled-S
on the qubit pair, and measure data X. For a resource state with Bloch vector
(x,y,z), the induced data observable is (x+y)(X-Y)/2. On the data=1
subspace the joint gate applies SX to the resource, so the off-diagonal entry
of the effective observable is tr(SX rho)=(1+i)(x+y)/2.
Clifford setting rotations give the two sum and difference directions on
each of the three Pauli planes. The Bell-transpose and Pauli-outcome signs
are those of the usual Renou functional. Each CHSH block equals 2(x+y),
hence T=6(x+y). For the fallback resource x+y=1. For the successful
resource x+y=24/17, yielding T=34677/4096.

The control flags and all path components stay in the experiment. No adverse
outcome is renormalized away. For an alternative without amplification, repeat
the raw preparation n times, select the first successful bank with reversible
gates, and use the fallback if every bank failed. Then
T=6[1+(7/17)(1-(15/32)^n)]. For n=2 the score is 4059/512; for n=3
it is 134613/16384.

## Finite family approaching the complex maximum

Replace 8 paths with L=2^k. Set A to the nearest even integer to L/sqrt(2).
Use (L+A)/2 plus signs and (L-A)/2 minus signs on the q=0 branch. On
the q=1 branch use L/2 unit phases and L/2 phases i. The selected amplitudes
are (A,L(1+i)/2)/(L sqrt(2)). Therefore p=(A^2+L^2/2)/(2L^2) tends to
1/2, and x+y=2AL/(A^2+L^2/2) tends to sqrt(2). A single amplification
per member makes the failure probability tend to zero. The complete
finite-protocol scores approach 6sqrt(2). Integer-coefficient scores from
sharp starts and finite schedules with only fourth-root gains and equal-degree
layers are rational, so the irrational limit cannot be attained exactly under
these premises. Classical mixing with arbitrarily selected real weights does
not invalidate the nonattainment of a pointwise upper bound.

Each computational-basis permutation or phase gate is degree one. It can be
padded by H on a private separable dummy qubit; successive dummy operations
remain independent of the measured system. H steps are degree two by
themselves. A clocked block shift with one block per padded gate gives a single
time-independent degree-two operator. Alternatively, the needed reversible
logic compiles into Clifford+controlled-S. Three controlled quarter phases
using b, c and b xor c as controls supply
i^(ab+ac-a(b xor c)) = (-1)^(abc), implementing CCZ and hence Toffoli
with H gates. Conjugates, inverse phases and a finite number of clean local
bits give the required classically controlled signs and swaps. Source-local
schedules and the three laboratories may be serialized on disjoint registers.

The companion RootResourceVerify.py computes all amplitudes of one flag bank,
applies the amplification exactly, proves the normalized injection identity
symbolically, and checks the CHSH coefficients and finite scores. Its network
calculation uses the reduced two-Bell-pair correlator identities.
