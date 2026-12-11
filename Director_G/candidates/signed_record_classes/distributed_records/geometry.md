# Which disjoint observers can read the same carrier?

**G6 candidate ontology — givens and stipulations, partial v0.1.**

**Partial signed-record candidate.** Redundant classical-looking records and globally reversible phase storage can coexist. To test the distinction, prepare a calibrated input phase, specify the physical sites each observer can reach, and ask which measurement distinguishes that preparation from an unread classical mixture. Agreement among observers alone can be perfect in both models. The finite circuits below assume clean blanks, reversible controlled routing, balanced signed splitters and the ordinary squared readout. The storage comparisons apply over an interval during which the specified memory is held coherent.

Riedel already exhibits arbitrarily redundant incompatible observables on a rectangular Shor code and identifies the role of overlapping record regions. His main compatibility theorem concerns records of a given many-body state under a condition on pairs of regions. The test here uses discrimination of calibrated preparations, enumerates the information in every subset of the same code, and gives a decoder, disjoint-read error bound and correlated failure controls. The previously checked copy-and-erase walk also loses its parity fringe upon ignoring one of its parity bits. [Shor, 1995](https://doi.org/10.1103/PhysRevA.52.R2493) · [Riedel, Fig. 1 and Appendix C](https://arxiv.org/pdf/1608.05377#page=8) · [Earlier redundant-record parity calculation](../../../Checking_parity_in_redundant_records.md)

## A sharp test for two disjoint records

A single input qubit goes through the same preparation-independent encoder into two disjoint record regions and any other degrees of freedom. One observer guesses the input sign \(z=\pm1\) on equiprobable \(Z\)-eigenstate preparations. The other guesses \(x=\pm1\) on an analogous \(X\) panel. The two fixed readers must admit simultaneous operation, with no independent copy of the input and no preparation-label side channel. They may have unequal errors on the two signs. Count every launch and set \(b_Z=2P_Z(\mathrm{correct})-1,\ b_X=2P_X(\mathrm{correct})-1\).

Pull the joint effects of their signs back through the encoder to a four-outcome measurement \(G_{zx}\) on the input. They are positive and sum to \(I\). Averaging over each balanced input panel gives \(b_Z=\tfrac12\sum_{zx} z\,\mathrm{tr}(G_{zx}Z)\) and \(b_X=\tfrac12\sum_{zx}x\,\mathrm{tr}(G_{zx}X)\). For any real weights \(u,v\), the matrix \(uz Z+vx X\) squares to \((u^2+v^2)I\). Therefore
\[
 u b_Z+v b_X=\tfrac12\sum_{zx}\mathrm{tr}[G_{zx}(uzZ+vxX)]
 \le\sqrt{u^2+v^2},\qquad b_Z^2+b_X^2\le1 .
\]
When both success rates are equal their maximum is \((1+1/\sqrt2)/2\). Either perfect sign consumes the entire bias budget. This argument allows biased meters, arbitrary fixed input-independent ancillas, and any distribution of readout errors. Related approximate joint-measurement results characterize compatible noisy qubit observables. [Busch and Heinosaari, 2008](https://arxiv.org/abs/0706.1415)

**Reversible saturation.** Prepare one record blank in the real state \(\alpha|0\rangle+\beta|1\rangle\), with nonnegative amplitudes and \(\alpha^2+\beta^2=1\). Apply a source-controlled XOR into this blank and copy its coordinate to as many blank \(Z\)-record bits as desired. Apply a balanced Hadamard to the source and similarly copy its coordinate to the \(X\)-record bits. Each bank can now be distributed to separate sites. The two signs have joint effect
\[
G_{zx}=\tfrac14\big[I+z(\alpha^2-\beta^2) Z+x(2\alpha\beta)X\big].
\]
For example, for a \(+1\) blank read its two input amplitudes are weighted by \(\alpha,\beta\); the source splitter adds or subtracts them according to the \(X\) bit. The other blank read exchanges the weights. The two squared biases sum to one. A blank with amplitudes \(12/13,5/13\) gives respective success probabilities \(144/169\) and \(289/338\). This additional unbalanced preparation requires calibration; the grid circuit below needs only balanced splitters and XORs. Every observer in a bank sees precisely the same sign. Copy counts can therefore increase without improving either bank's accuracy.

**Abstention control.** A random choice between an exact \(Z\) read and an exact \(X\) read can give both banks perfect *conditional* accuracy if the other bank abstains on each run. In that example the two retention rates sum to one. In fact, this is the largest possible sum at zero conditional error. Each conclusive \(Z\) effect must be supported on its claimed one-dimensional eigenspace, as must each conclusive \(X\) effect. An outcome on which both readers are conclusive would have to be supported on their zero intersection. The two total retention rates are computed on the same maximally mixed average preparation.

## The rectangular code and its access geometry

Lay out \(r\) rows of \(s\) two-level sites, \(r,s\ge2\). Put \(|C_\pm\rangle=(|0^s\rangle\pm|1^s\rangle)/\sqrt2\). A real isometry encodes
\[
V|0\rangle=|C_+\rangle^{\otimes r},\qquad V|1\rangle=|C_-\rangle^{\otimes r}.
\]
Start with input \(b\) at the first site and zeros elsewhere. Copy its coordinate to one seed in each other row, apply a Hadamard to each seed, then fan out that seed to the other sites in its own row. Each outgoing row is constant in the computational basis. For row values \(v_1,\ldots,v_r\) the signed amplitude from input \(b\) is \(2^{-r/2}(-1)^{b\sum_i v_i}\). Linearity specifies the route from a superposed input. No intervening observation is required. This is the normalized code of Riedel's Appendix C. [Riedel, Eqs. 22–25](https://arxiv.org/pdf/1608.05377#page=8)

Every full row has an \(X\)-parity equal to logical \(Z\). Choosing one site in each row gives a product of physical \(Z\) operators equal on the code to logical \(X\), since it changes the sign of each row cat. In particular each of the \(r\) mutually disjoint rows perfectly reads logical \(Z\), and each of the \(s\) mutually disjoint columns perfectly reads logical \(X\). Each row meets each column. Measuring one logical observable can disturb the other. A row and a column in this example do not meet the cross-family disjointness hypothesis of the bound.

For any subset \(S\), the following classification gives the entire reduced input channel. “Only \(Z\)” or “only \(X\)” means the marginal depends on that Bloch component alone and admits its exact binary measurement.

| Contains a complete row | Meets every row | Information in \(S\) |
|:---:|:---:|---|
| No | No | Independent of the input |
| Yes | No | Only logical \(Z\) |
| No | Yes | Only logical \(X\) |
| Yes | Yes | Entire qubit, recoverable coherently |

For the diagonal inputs, losing a site of a row makes the two row-cat marginals equal. Hence if all rows are incomplete the two diagonal inputs give identical marginals. For off-diagonal input \(|0\rangle\langle1|\), the output is the product of \(|C_+\rangle\langle C_-|\) over rows. Omitting an entire row makes its partial trace zero. Keeping a nonempty proper part of each row reduces each factor to a real diagonal difference proportional to \(|0\ldots0\rangle\langle0\ldots0|-|1\ldots1\rangle\langle1\ldots1|\). Only the real component of the logical off-diagonal survives in this case. The parity representatives establish the positive entries in the table. The proof also classifies a complex input's imaginary coefficient if one is admitted at the interface.

**An explicit coherent decoder.** If \(S\) contains a complete row and touches every row, choose pivot \(p\) in that full row. Apply CNOT from \(p\) to every other site of the full row. Then apply CNOT from one retained site in each of the other rows to \(p\). End with \(H_p\). Under these gates the full-row physical \(X\)-product becomes \(Z_p\) and the chosen transversal physical \(Z\)-product becomes \(X_p\). Both act as their corresponding logical Paulis. The decoder therefore transfers the entire input to \(p\), including its correlations with an untouched external reference. The gate list assumes coherent routing between the named sites inside the accessible region. Disconnected observers able only to compare classical signs can read a listed parity without being able to execute this coherent decoder.

**A test against an unread branch.** Compare the reversible preparation \(V|+\rangle\) with the mixture \([V|0\rangle\langle0|V^\dagger+V|1\rangle\langle1|V^\dagger]/2\). Every row's logical \(Z\) record has the same law, including the unanimous signs of any number of rows when read in that basis. A region missing a row has identical full density operators under the two preparations. Any region meeting every row can read logical \(X\); its positive probability is one for the coherent preparation and one half for the mixture. The resulting total variation distance \(1/2\) attains the global trace distance. The comparison tests preservation of a calibrated phase and the specified dephasing alternative. Agreement on the row records supplies no premise that a branch actually occurred.

## Correlated faults and causal limits

Apply a physical \(Z\) to every site of one chosen column. This is exactly logical \(X\). Thus every row's \(Z\) report flips together and the corrupted word is another valid codeword. If the column is uniformly chosen, each site suffers a phase flip with marginal probability \(1/s\); the majority is wrong with certainty on logical \(Z\) inputs. A fair choice between this attack and no error gives site rate \(1/(2s)\), majority error \(1/2\), and no syndrome distinguishing the two logical alternatives. Independent local flips with the same site marginals define a different joint law.

Even if the readers' own error marginals are bounded, majority voting has a sharp failure limit. For odd \(m\) readers with each error probability at most \(e\), write \(h=(m+1)/2\). Counting error indicators gives \(P(\mathrm{wrong\ majority})\le\min(1,me/h)\). Attain it by choosing a uniformly random \(h\)-element faulty subset with that probability and making no errors otherwise. Three readers can each err on one third of the trials while the majority errs on one half. The fully correlated alternative, in which all three flip together on one third of trials, gives unanimous agreement and majority error one third. They have the same individual error rates.

For an already encoded rectangular square lattice, suppose each additional tick uses only nearest-neighbor quantum gates and messages traveling at most one edge. The backwards causal cone of a single output site \((i,j)\), zero indexed, lies inside its Manhattan ball of radius \(d\) after \(d\) ticks. Before \(d=\max(j,s-1-j)\), the ball contains no complete row, so a local output has zero bias for logical \(Z\). Before \(d=\max(i,r-1-i)\), it misses a row and has zero bias for logical \(X\). Coherent recovery requires both bounds. These are necessary bounds for the single-site output, assuming local auxiliary states carry no input side information. A team recording distributed outcomes at once still has to convey them to a specified site to form a common result there. Routing, gate scheduling, the original encoding time and memory lifetime are separate physical costs.

## Replay

Run `python -B check_geometry.py` from this directory with standard Python. The checker builds the actual encoder columns and disjoint-bank effects, reduces the signed input matrices on every subset of four grids, runs the decoder on every authorized region, and checks every column fault. On a \(3\times3\) grid the 512 subsets split into 127 with no input information, 42 with logical \(Z\) alone, 216 with logical \(X\) alone and 127 with coherent recovery. The general-size claims use the derivations above. [Exact checker](check_geometry.py)
