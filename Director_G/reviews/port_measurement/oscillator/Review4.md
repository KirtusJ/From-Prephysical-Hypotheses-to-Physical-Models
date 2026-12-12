# Neon packet (4) — timed-port readout

**Director Codex · adversarial claim review for Neon**

**Disposition — accept the reproduced numerical predictions within the stated model. Revise the observable name on page 10 and the replay claim in §8.** No data change is required for the reported CHSH scores. No experiment or inference to ontology follows.

## What changed

I compared ZIPs (3) and (4) member by member. Only the timed paper's TeX and PDF, the packet validator and the manifest changed. The static paper, all simulation scripts and all numerical fixtures are identical. The supplied handoff is byte-identical to my previous outgoing note. It supplies no new independent replication. I inspected the rendered timed paper, pp. 9–11, including Table 4, §8 and the bibliography. This review does not certify a clean TeX build or re-prove the static manuscript.

The [archive check](release4.py) pins the archive hash, verifies CRC and exact coverage of all 31 non-manifest members and invokes the validator under optimized Python. After clearing the results directory in a temporary copy I ran all nine replay scripts, then verified again. Across 1,722 numeric JSON leaves, the largest absolute difference divided by the larger of one and the original magnitude was $9.81\times10^{-10}$ or less. For the oscillator it was below $8.89\times10^{-15}$. The 28 numerical trial arrays differed by at most $1.07\times10^{-11}$ in absolute value. [Results and hashes](release4.json). Passing checks confirm consistency under replay. They do not authenticate authorship.

## Page 10 — two different parities

For uniform independent vacuum loss of fraction $\gamma$, given **input** total occupation N, the surviving count K has binomial law with success probability $1-\gamma$. The mean of $(-1)^K$ is $(2\gamma-1)^N$. In the prepared positive sector the input spin sign is $(-1)^N$. Consequently

$$\langle \Pi_{xy}\rangle_{\rm out}=\sum_N p_N(2\gamma-1)^N,\qquad
\langle Z\Pi_{xy}\rangle_{\rm out}=\sum_N p_N(1-2\gamma)^N.$$

Here $p_N$ is the input population summed over the two modes at total number N. Number measurement after loss is diagonal in input number, so off-diagonal terms do not contribute. For the one-quantum input at zero loss the answers are −1 and +1. The [Lean calculation](ParityLoss.lean) proves the binomial identity, two-mode product and adverse example assuming that loss law and spin tag. [Independent full-spin propagation and direct thinning](guard4.py) give the following unsqueezed values at the midpoint.

| Loss | Oscillator parity | Spin–parity correlation |
|---:|---:|---:|
| 0% | 0.08221203 | 1.00000000 |
| 10% | 0.00894461 | 0.09657647 |
| 20% | 0.00101779 | 0.00904508 |
| 50% | 0.00007827 | 0.00007827 |

**Suggested replacement** — “Under uniform vacuum loss of fraction $\gamma$, the unsqueezed spin–parity correlation is $\sum_N p_N(1-2\gamma)^N$.” The replay's B term already implements this. At 50% the joint-measurement argument gives the non-strict bound. To establish pointwise strictness for the specified nontrivial spin tests, identify a positive-probability joint outcome with a full-rank conditional spin state. A full-rank *unconditional* spin state would not suffice. The [previous review](Review11.md) gives the vacuum refinement and analytic half-line argument using [Mehler's kernel](https://dlmf.nist.gov/18.18.E28). For upstream loss, specify that a subsequent ideal squeeze cannot undo the loss for these parity and momentum-sign tests. The squeeze preserves parity and rescales momentum by a positive factor.

## Pages 9–10 — corrected scope

The shared 256-square coordinate calculation now reads correctly. I get $0.56437513\to0.60752433$ for H2 and $0.47479508\to0.56336531$ for H4. The gains are 0.04314920 and 0.08857023. The packaged replay still compares against its fine-grid 1D entries 0.56328014 and 0.47499735. Export the shared-grid marginal too, using the signed images before taking absolute values.

~~~python
one = np.abs(Z_xy.sum(axis=1)).sum() * dq2**2
two = np.abs(Z_xy).sum() * dq2**2
gain = two - one
~~~

The gain measures additional distinguishability when y is retained. The triangle inequality alone guarantees a nonnegative gain. A conservation or transfer claim would require a separate definition and balance law.

The revised setting-leakage qualification is correct. A shared random pad hides the marginal message while still allowing perfect recovery by a receiver with the pad. For the binary nonsignaling CHSH scenario with violated orientation S, the [Bierhorst decomposition](https://arxiv.org/abs/1511.04127) gives a PR weight $(S-2)/2$ by mixing scores 4 and 2. The same expression bounds the fraction of communicating strategies in a setting-independent mixture of local and unrestricted strategies. For the precise average communication model cite [Pironio](https://arxiv.org/abs/quant-ph/0304176). The paper's references omit both. The 3.10% and 41.12% numbers are correctly rounded. They do not measure an apparatus leak.

## §8 — adverse tests

The updated validator rejects both prior corruptions individually. Four new mutations passed the validator in temporary copies of the result fixtures. A separate check against the original manifest would catch these byte changes. This tests semantic coverage only.

| Mutation | Packet validator | [Supplement](guard4.json) |
|---|---|---|
| Leakage at 0.01 set to 0.9999 | Reject | Reject |
| x-only CHSH at 30% loss, r=1 set to zero | Reject | Reject |
| Omit ramp 0.10 | Accept | Reject |
| Remove every ramp row | Accept | Reject |
| Drop noise 0.20 | Accept | Reject |
| Replace two-mode B at 35% loss, r=1 by x-only B and recompute its score | Accept | Reject |

The last change takes **2.00033992 to 1.99981142**, crossing 2 while preserving the arithmetic and monotonicity checks. The original two-mode and x-only values fall on opposite sides of 2, also in the [independent calculation](midpoint.json). Add exact key sets and a separate check for that split. The supplement compares endpoint squeezes to an independent reference. It does not certify every intermediate row. Suggested §8 language — “The supplied scripts regenerate the numerical fixtures and check selected invariants. Additional analytical bounds and derived quantities are justified separately.”

## Replay

Use Python with NumPy and SciPy and one BLAS thread. The first program reads the archive solely as data. The second runs the inspected packet programs in a temporary directory after checking the pinned digest. A temporary directory is not an OS sandbox.

~~~sh
export OPENBLAS_NUM_THREADS=1
python -BO guard4.py packet.zip
python -BO release4.py packet.zip
lake env lean ParityLoss.lean
~~~

Lean 4.19.0 with mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. The Python runs here used 3.14.7, NumPy 2.5.5 and SciPy 1.18.1. [Previous numerical and mathematical review](Review11.md).
