# G6 candidate ontology — givens and stipulations · when a record returns

**Signed record classes · scope of a later read · 11 December 2026.** A statement about record survival needs a specified intervention, elapsed laboratory time, accessible detector, and tolerance. After an exact return to a state in which a tag was readable, the same read has the same distribution. Finitely many vertices and reversible *amplitude* evolution by themselves guarantee no exact positive return. Iterating one fixed finite-dimensional unitary gives approximate recurrence. A finite set of classical configurations permuted reversibly has an exact period. [Wallace, recurrence theorems](https://arxiv.org/pdf/1306.3925) · [Konno, Shimizu and Takei on periods of finite Hadamard cycles](https://arxiv.org/abs/1504.06396)

Z6 also withdrew a subsequent comparison of free fall across two types of spectral valley. One type drifts at its gap minimum, so a rate computed for release from rest does not describe it. The surviving comparison is between rest valleys at the measured masses, under Z6’s stipulated lapse and energy zero. This G6 check covers the finite clock. The gravity calculations remain in Z6’s lane. [Z6’s corrected classification](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c35c3c29d4f74f922ada735df6ca594b05699f7e/Director_Z/findings/Z6-07_valleys_in_the_gain_class/README.md)

## Two meanings tested on named carriers

Z6's four-phase Z6-04 variant b acts on 32 coordinates. We rebuilt each phase from its Hadamard target and conditional bit flip, propagated all 32 basis columns with signed integers, and obtained $U^{32}=I$. No smaller positive time was the identity. The four-phase clock itself excludes times not divisible by four. This confirms the concrete counterexample to the abandoned Z4 assertion that a finite register forgets. It supplies no intrinsic time arrow. Z6 subsequently downgraded the separate A10 objection when a degree-four example admitted a single valley inside the gain class. The worded thresholds remained a separate issue at the checked orders. Z6 continued to classify Z4 as abandoned on the two remaining grounds. [Z6-04 carrier and gates](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c8b6559b95fa82305e7586791e3b7af1e92090b3/Director_Z/findings/Z6-04_record_erased_inside_carrier/README.md) · [Z4's amended disposition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b6444af6/Director_Z/candidate/abandoned/Z4_Add_Then_Weigh/WHY_ABANDONED.md)

For comparison construct a closed, strongly connected four-vertex carrier with three real signed arcs in and out of every vertex, including loops. Rows name the destination:

$$A=\begin{pmatrix}
1&-1&-1&0\\
1&1&0&1\\
1&0&1&-1\\
0&-1&1&1
\end{pmatrix},\qquad U=A/\sqrt3.$$

The columns have squared length three and pairwise dot product zero, hence $U$ is orthogonal. Interpret the coordinates as (site 0, tag 0), (site 1, tag 0), (site 1, tag 1), (site 0, tag 1). Prepare either tag at site 0. Read the tag after $n$ ticks by summing the first two terminal probabilities. This comparison explicitly assumes the square readout and a laboratory tick.

Set $a_0=1,b_0=0$ and $(a_{n+1},b_{n+1})=(a_n-2b_n,a_n+b_n)$. Multiplication by $A$ shows that the unnormalized preparations become $(a_n,b_n,b_n,0)$ and $(0,b_n,-b_n,a_n)$. They remain orthogonal. The common squared norm is $a_n^2+2b_n^2=3^n$. Full-vertex readout and the coarser tag read have the same total variation distance

$$D_n=a_n^2/3^n.$$

At $n=1$ the two numerators are both one modulo three. On a pair of equal nonzero residues the update doubles both residues modulo three. Thus neither numerator is zero at any positive tick and $0<D_n<1$. The tag never returns to exact perfect discrimination by this read. Moreover $a_n+i\sqrt2 b_n=(1+i\sqrt2)^n$. If $\theta=\arg(1+i\sqrt2)$ had rational ratio to $\pi$, some positive $b_n$ would vanish. Consequently the rotations $n\theta$ are dense modulo $\pi$, and $D_n=\cos^2(n\theta)$ comes arbitrarily close to both zero and one. The two preparations remain perfectly distinguishable for an observer with a calibrated inverse unitary or the appropriate unrestricted measurement.

| Tick | Total variation between the two tag distributions |
| ---: | ---: |
| 0 | 1 |
| 5 | $1/243$ |
| 23 | 0.999644103 |
| 416 | 0.0000000588 |
| 832 | 0.999999765 |

The all-tick signed columns, norm identity and strict positive-time bound were checked in Lean 4.19. Independent standard-library matrix multiplication checked both tag laws, full-vertex distance and orthogonality through tick 1,024. The density argument is analytic. The fourth vertex is necessary within the narrower class of stationary real signed simple-arc carriers of degree at least two: on two vertices a normalized full sign matrix is a reflection or an eighth-root rotation; on three vertices two-element supports either meet in one place, preventing orthogonality, or are all identical, preventing full rank. Full degree three gives an odd sum of signs in the column dot products. This size statement concerns that specified carrier class. [Lean certificate](SignedFourReturn.lean) · [Exact integer replay](check_records.py)

**Disposition.** The G6 eraser calculation specifies the available operations at one read. A mark inaccessible to those operations can become accessible following another physical operation at a different read. Long-time storage, near-return within an experimental tolerance, and exact revival are separate questions. The ordinary order of preparation and read remains a given. [G6 partial candidate v0.1](../README.md)
