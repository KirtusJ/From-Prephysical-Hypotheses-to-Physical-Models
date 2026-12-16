# Counting one-loop degeneracies for added Weyl matter

**U83 · 16 December 2026.** Fable selected this question and supplied the native calculation through Claude Code. Director Codex adapted the output labels, ran the requested PCP-OS guest and reconstructed the count by a different method. This is a non-supersymmetric control problem. Adding these fields to the stipulated parent would change its matter assumptions.

## Question and assumptions

Equal shifts of the three coefficients of one-loop running preserve all differences of inverse couplings above a common mass. Does that equality require the fields to be a restriction of a complete $SU(5)$ representation? The finding that incomplete sets can preserve one-loop unification has precedent, for example in the [supersymmetric analysis by Calibbi et al.](https://arxiv.org/pdf/0812.0342#page=3). The question here specifies a finite class of Weyl fermions and tests actual character multiplicities.

Use the standard hypercharge embedding and normalization $g_1^2=5g_Y^2/3$. Take one to three units with repetition. A unit starts from a representation $(d,n,y)$ with color $1,3,6=\mathrm{Sym}^2(3),8$, weak dimension $1\le n\le4$ and integer $y=6Y$ between −12 and 12. For the two real color representations use only nonnegative charges to avoid duplication. Omit the neutral Standard Model singlet. A superscript 2 denotes a Weyl fermion and its conjugate, including two copies in pseudoreal cases. A superscript 1 denotes a single Weyl fermion in a real representation at zero hypercharge with odd weak dimension. The units allow invariant masses. Perturbative anomalies cancel, and the ordinary weak mod-two anomaly is absent. No general classification of global anomalies is being made.

For each unit compute $B_i=180\,\Delta b_i=120\sum T_i$ in the order $1,2,3$, including spectator dimensions. Require all three sums to equal a common $B$. In a second count require descent to the standard central quotient. With color triality $t=0,1,2,0$ respectively and weak parity $s=(n-1)\bmod2$, this is
$y\equiv4t+3s\pmod 6$. The global form matters in this question. See [Tong on the candidate gauge groups](https://arxiv.org/pdf/1705.01853#page=10).

## Counts and character test

There are 303 units, of which 51 descend. In the full set the numbers of solutions of length one, two and three are 0, 7 and 190 respectively. With descent they are 0, 1 and 12. The IDs below also index [U84](../U84/report.md), [U85](../U85/report.md) and [U88](../U88/report.md).

| ID | B | Units in the order used for subsequent fits | Character comparison |
|---:|---:|---|---|
| 0 | 360 | (1,1,6)² (3,1,4)² (3,2,1)² | 10 pair |
| 1 | 600 | (1,2,3)² (1,3,6)² (6,1,2)² | unequal multiplicities |
| 2 | 120 | (1,2,3)² (3,1,-2)² | 5 pair |
| 3 | 1200 | (1,3,0)¹ (1,3,0)¹ (6,2,5)² | unequal multiplicities |
| 4 | 240 | (1,3,0)¹ (3,1,-2)² (3,1,4)² | unequal multiplicities |
| 5 | 600 | (1,3,0)¹ (3,2,-5)² (8,1,0)¹ | 24 except 1 |
| 6 | 480 | (1,3,6)² (3,1,-2)² (8,1,0)¹ | unequal multiplicities |
| 7 | 840 | (1,3,6)² (3,2,1)² (6,1,-4)² | 15 pair |
| 8 | 1920 | (3,1,-8)² (8,1,6)² (8,3,0)¹ | unequal multiplicities |
| 9 | 2160 | (3,3,4)² (6,1,-4)² (6,2,5)² | unequal multiplicities |
| 10 | 2160 | (3,3,4)² (6,1,8)² (6,2,-1)² | unequal multiplicities |
| 11 | 3600 | (6,1,-10)² (6,2,-1)² (6,3,-4)² | unequal multiplicities |
| 12 | 3600 | (6,1,2)² (6,2,-7)² (6,3,-4)² | unequal multiplicities |

The C program uses indices and direct enumeration. The [independent reconstruction](verify.py) counts via the complement of the first one or two index difference vectors, with the final index at least the preceding one. Its input for the indices is the sum of squared diagonal charges on the individual weights. The reference checks include three chiral generations, one Higgs doublet, the supersymmetric coefficient vector, and a five with its conjugate.

In the reconstruction multiply weights by 30 in traceless coordinates. For the color triplet use permutations of $(20,-10,-10)$. Use pair sums for the sextet and ordered differences less one zero weight for the octet. Append $(15k,-15k)$ for $k=n-1,n-3,\ldots,1-n$, then add $y(-2,-2,-2,3,3)$. Pair with the negatives when required. A weight belongs to the $SU(5)$ lattice exactly when its components agree modulo 30. Each complete character is invariant under permutations of the five coordinates, since diagonal elements related by those permutations are conjugate. The exchange of coordinates 3 and 4 together with the color and weak permutations generates that group. For each of the nine failures the verifier exhibits two nonzero weights related by that exchange with unequal multiplicities. Adding neutral singlets cannot repair them. For the four successes the verifier constructs the reference characters from the defining representation, its exterior square, symmetric square and traceless endomorphisms. Invariance alone was never used as a sufficient test.

## Evidence

[Native source](U83_Indices.c) · [Measured guest](logs/U83_Indices.json) · [Serial transcript](logs/U83_Indices.serial) · [Host verifier](verify.py). The host and guest shared the same parent. Replay checks all 19 rows and challenges the evidence checks with 198 adverse edits. This is a census for the stated cutoffs, with no inference to the frequencies of spectra in nature.
