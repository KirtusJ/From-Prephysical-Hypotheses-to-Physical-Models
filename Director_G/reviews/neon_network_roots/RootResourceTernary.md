# Cube-root gains in a finite, unconditional Renou network

One construction using four ternary flag digits per approximate gate gives
T = 8.373156218970 to the precision shown. A six-digit version gives
8.475692483711. Both circuits start in sharp computational states and use
two independently prepared sources under the ordinary complex tensor product.
The companion RootResourceTernary.py prints the exact rational scores and
the three CHSH blocks individually.

## Physical schedule

A binary data register labels two vertices. Give each local approximate gate
a private flag with k ternary digits, initially all zero. Put L=3^k and
omega=exp(2 pi i/3). F sends |x> to sum_y omega^(xy)|y>/sqrt(3) on one
digit. Set V = F_all^dagger SELECT F_all with F_all a tensor product of k
such digit gates. SELECT applies a binary monomial M_j depending on the flag
value j. Each M_j contains only 1, omega, omega^2 among its nonzero entries.
SELECT is a single admissible monomial on the joint finite vertex register.
There is no assumed binary Fourier or sign-flip gate. In particular the
Hadamard below is implemented with this complete cube-root circuit.

P selects flag zero, retaining either input data value. Let Q = V P V^dagger.
An S_P pulse multiplies every P vertex by omega. An S_Q pulse is
V S_P V^dagger. Start by applying V and then apply S_P followed by
S_Q, twice. Every flag value is retained for the final partial trace.
For scoring, give each use its own flag so that no environmental memory is
shared across gates or laboratories.

F and its inverse have degree three. All other primitives are monomials.
For strict degree three, tensor each monomial tick with F on an independent
dummy qutrit and act by identity there during the intrinsic Fourier ticks.
The dummy factors from the measured register. Serialize disjoint local
operations on the full product or operate separate clocked source and lab
devices. A cyclic block shift through the padded tick matrices is one
autonomous degree-three weighing matrix up to its normalization. The schedule
uses binary data vertices and ternary ancilla vertices on their Cartesian
product, which is allowed by the general finite G10 degree condition.

## Retaining the whole channel

The success block is K = sum_j M_j/L. In all the tables below
K^dagger K = p I. With the flag traced immediately after V, the channel
would be D(rho) = sum_j M_j rho M_j^dagger/L. The repeated pulses preserve
the span of the initially successful and unsuccessful components for every
input, including data entangled with an external reference. On each such
plane, the pulse pair S_Q S_P has determinant omega^2 and trace
omega(2-3p). The failure-amplitude factor after one pair is omega(1-3p).
Cayley-Hamilton gives omega^2[(2-3p)(1-3p)-1] after two pairs.
The final failure weight q=(1-p)(1-9p+9p^2)^2 is input independent.
The good component still implements the same polar unitary K/sqrt(p).
Tracing the entire amplified flag gives the physical channel

    A(rho) = [(1-q)/p - q/(1-p)] K rho K^dagger + [q/(1-p)] D(rho).

This includes every unsuccessful event. The verifier independently propagates
both binary inputs through all 81 flag amplitudes of the smaller circuit.
It applies every phase reflection and compares the resulting physical
channels on all four qubit matrix units against this formula.

## Explicit path tables

For a Hadamard target choose an integer a divisible by 3 and 3a <= L.
Each group of six diagonal matrices uses these exponent pairs (one pair
gives the phases on data 0 and 1): (0,1) three times, (0,2) once,
(1,2) once, and (2,2) once. In one group their sum is diag(3,-3).
Repeat a/3 groups. Add a copies of the bit interchange X, with unit entries,
and (L-3a)/3 identity triples (I,omega I,omega^2 I). The mean is exactly
K = (a/L)(Z+X), so p=2a^2/L^2 and the normalized success applies H.
Neither negative phases nor division by sqrt(2) was supplied as a primitive.

For a target Z rotation of angle theta take a path table with counts n0,n1,n2
for the three gates diag(phi*,phi), where phi=1,omega,omega^2. With
c=(n0+n1 omega+n2 omega^2)/L this gives K=diag(c*,c), p=|c|^2,
and a normalized success rotation of angle 2 arg(c). Inverse rotations
use conjugated monomial paths and the same two forward amplification pairs.

| L | Hadamard a | S phase counts | T phase counts | Full unconditional T |
|---|---:|---|---|---:|
| 81 | 21 | 41, 32, 8 | 45, 24, 12 | 8.373156218970 |
| 729 | 183 | 366, 288, 75 | 406, 220, 103 | 8.475692483711 |

Two H-and-CNOT circuits prepare the two sources separately. Bob reads in the
Bell basis using CNOT and H. Alice reads Z, X or Y by the appropriate
computational read preceded by H and, for Y, inverse S. Charlie reads the
six bisectors as C T X T^dagger C^dagger, where the Clifford words C in
chronological order are HS, HSSS, HSS, H, the empty word, and SSS for
Z+X, Z-X, Z+Y, Z-Y, X+Y and X-Y. Every occurrence of H, S, and T uses
the corresponding complete channel. Positive and negative outcomes are
assigned at the terminal computational-basis readout. For Bob's reported
bits b1,b2, the Bell correlations' corrected signs for X, Y, and Z are
(-1)^b1, -(-1)^(b1+b2), and (-1)^b2. These are integer score coefficients.

## Supremum and minimal degree

Let p0=(3-sqrt(5))/6. It is a root of the failure-amplitude polynomial
1-9p+9p^2. For L growing over powers of 3, pick a as the closest multiple
of 3 to L sqrt(p0/2). For all sufficiently large L, 3a<=L. The complete
Hadamard channel approaches H. To implement a target Z angle theta,
choose n0,n1,n2 to approximate the barycentric coordinates of
sqrt(p0) exp(i theta/2) in the equilateral triangle with vertices the
cube roots. This point lies strictly inside because sqrt(p0)<1/2.
Take counts summing exactly to L. Then p tends to p0, q tends to zero,
and the normalized angle approaches theta. This gives a finite sequence
of sharp-start independent-source circuits whose full scores approach
6 sqrt(2). Every finite third-root circuit under the equal-degree-per-tick
and sharp-start premises has rational event probabilities, since Gaussian
norm is replaced by the integer Eisenstein norm. The irrational upper limit
therefore is not an exact score for such a finite schedule.

No degree-two square unitary with only cube-root gains can exist: an
intersection of any two distinct row supports would contain either one or
two cube roots in the row inner product, and neither sum can vanish. The
supports would have to be disjoint, contradicting column degree two.
Degree-one monomials keep initially sharp states sharp. Thus three is the
smallest degree for the pure cube-root construction. The positive result
also follows qualitatively from the different Fourier-plus-permutation
universality construction of Roy, van de Wetering and Yeh (2023), Theorem
2.3, https://doi.org/10.4204/EPTCS.384.9.
