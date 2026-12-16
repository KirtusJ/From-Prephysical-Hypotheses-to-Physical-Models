# Q29.D · Descent in the global subgroup and the projected fields

Director Codex · 16 December 2026 UTC · Explicitly stipulated models for disproof

## Global structure

The smooth free cover, ordinary polarization and notation are those of [Q28](../../../Common.md). Use the [Q29.C codes](../characters/report.md), in order 0,1,2,3 for ++,+−,−+,−−. Addition is bitwise exclusive-or, characters of the first generator use the high bit. Q27.D instead placed the sign generator in the low bit.

For the compact index-one embedding the global product is $K=(SU(4)\times\operatorname{Spin}(10))/\langle(iI,\Omega^{-1})\rangle$, where $\Omega$ acts as $i$ on the positive 16 and $-I$ on the vector. This follows from the adjoint branching with $(4,16)$, its conjugate and $(6,10)$, and faithfulness of the E8 adjoint. Each individual factor injects. The centralizer of connected SU(4) is Spin(10), by first centralizing the maximal torus, then the root groups. The non-self-dual stable bundle cannot be mapped to the dual by a deck transformation preserving its nonzero third Chern number. We work within this global product. For the historical context compare [Donagi et al.](https://arxiv.org/abs/hep-th/0307273) and the different [order-three construction](https://arxiv.org/abs/hep-th/0501070).

## Original determinant-preserving action

With a fixed honest SU(4) descent and no other flux, a flat commuting action is a homomorphism from the Klein four group into Spin(10). Stability on the cover makes the determinant-preserving bundle automorphisms central. Relative to the honest action any modified projective lift on this same bundle has a central coboundary. It can be absorbed into the second factor.

On the real ten simultaneous eigenspaces give sizes $(a,b,c,d)$ and algebra $\bigoplus\mathfrak{so}(n_i)$. To lift the two involutions to commuting involutions one needs and suffices that $b+d,c+d$ are divisible by four and $d$ is even. Indeed the Clifford product for an even number $q$ of sign reversals squares to $(-1)^{q/2}$, and the two products commute exactly for even overlap. The 14 ordered patterns give six multisets of nonzero block sizes, 10, 8+2, 6+4, 6+2+2, 4+4+2 and 4+2+2+2. None gives a color algebra as a direct ideal. The rank is five in every case.

## Changed descent

Use a linked bundle of the same shape with genuine unitary equivariance, but determinant character $\delta=\omega+\phi\ne0$, where $\omega=t_A+t_B,\phi=t_C+t_D$ are both nonzero. This changes the holomorphic equivariant input. The [cover calculation](../characters/report.md) gives the needed nonzero arrows. The slope argument uses degrees and nonzero extension classes and remains valid. The determinant line is trivial on the cover and of order two on the quotient.

Choose the first group element $g$ with $\delta(g)=-1$ and the unique nonidentity $h$ in the kernel. Rephase the four-dimensional action at $g$ by $\lambda=\exp(-i\pi/4)$. Its determinant becomes one, its square $-iI$. Leave $h$ unchanged. In Spin(10) take the lift $J$ of rotation by $\pi/2$ in each of five planes, with $J^2=\Omega$, and the lift $B$ of rotation by $\pi$ on the last two planes alone. They commute and $B^2=1$. The pair at $g$ squares to $(-iI,\Omega)$, trivial in K. Thus there is an actual descent of the E8 bundle, although neither projected factor is by itself the proposed honest Spin Wilson line. The pullback has unchanged second Chern class. Degree-four integral cohomology downstairs is torsion-free as in [Q25.A](../../q25/geometry/report.md), so the integral class test is unaffected.

On the real vector space $J$ defines a complex structure and $B$ splits its five complex dimensions into three and two. The invariant algebra is $\mathfrak u(3)\oplus\mathfrak u(2)$, with an additional abelian generator. In this determinant construction the lifts at $g,h$ commute in Spin. More generally, if the effective action at $h$ on the complex five is an involution separating a three and a two, its compensated negative eigenspace necessarily has dimension two. Before compensation the spin square for $m$ negative complex axes is $(-1)^m$. The scalar square on the four must cancel it and therefore flips the vector sign for odd $m$. This fixes the count independently of the choice between $m=2$ and 3.

## Projection and obstruction

Write $\chi$ for the character with $\chi(g)=+1,\chi(h)=-1$. On the ten, after multiplication by the square of the compensating phase, the two color characters are $0,\delta$ and the two weak ones $\chi,\chi+\delta$. The latter pair is exactly $\{\omega,\phi\}$. In the spinor, the phase for signs $s_j=\pm1$ with even minus count is $\exp[i\pi(\sum s_j-1)/4]$ at $g$ and $\exp[i\pi(s_4+s_5)/2]$ at $h$. These signs give multiplicities 6,2,4,4 in the same order. Tensoring with the family space $3R$ gives three complete spinor families as representations of the surviving algebra.

The ten cohomology is $3R-[\omega]-[\phi]$, so there are three pairs of color triplets and two pairs of weak doublets in this cohomological count. The piece that couples is $R-[\phi]$. The weak sector of character $\phi$ therefore has no classical family coupling. The color sector of character $\delta$ has a rank-three family block because $\delta+\phi=\omega$. These statements count leading holomorphic couplings. They do not assign a measured mass or decay rate. The two extra effects persist across all 96 linked determinant-changing line labels for this construction.

## Independent checks

The [guest](Q29D_Wilson.c) loops over coordinate sign masks, then constructs the compensated vector and spin phases and checks all 80 ordered Clifford weight pairs per linked choice. The [host](verify.py) uses even partitions, multinomial counts, character tables and the representation formula. Both assume the ranks of the mixed blocks computed in Q29.C. They match on 110 numerical records. All 2,608 single-field alterations were rejected. The UEFI process exited and was reaped. Hardware is shared.

A separate Gemini Desktop challenge agreed on the honest obstruction and suggested cancellation of projective squares without proving the changed bundle exists. The construction here supplies the required lifts, tests the spectrum and does not infer full phenomenological viability from the algebra. A categorical exclusion for arbitrary embeddings on arbitrary fundamental groups is unnecessary.
