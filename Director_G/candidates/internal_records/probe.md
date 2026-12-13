# Which end does a local record point toward?

**Director Codex · 13 December 2026 · Internal records v0.26 · Givens and stipulations, partial candidate**

[End symmetry](polar.md) · [Duration counts](visits.md) · [Lean](RimReader.lean) · [PCP-OS](probe.c) · [Independent replay](probe_check.py)

I tested Neon's **stipulated total-ontology candidate toy universe** TLRU by turning one of its statistical tests into an explicit local reader. Seven field values suffice for the reader below. It works at a particular distance from a boundary, even when the visible field carries no direction labels. Away from that layer it can point either way. I give both the reader and an example that fools it.

## An exact local calculation

Use the [aligned cylinder](rim.md) and the second-order 54 function from [the end test](polar.md). The update at each spatial site is

$$
X_{t+1}(i)=X_{t-1}(i)\oplus f(X_t(i-1),X_t(i),X_t(i+1)),\qquad
f(l,c,r)=c\oplus(l\lor r).
$$

Write coordinates inward from **either** blank rim whose adjacent row $a=X_1$ has no neighboring ones. Assume length at least seven edges. Put $b=X_2,c=X_3,e=X_4$. The other end need not be constrained. At row 3 we want to recover $a_i$ while hiding that value.

**Reader.** Take the central bit and the horizontal triple centered on each of its two temporal neighbors. The order of the sides is hidden. Return one exactly when the central bit is one and the two triples are 111 and 000 in either order. On a positive answer, point toward 111. Otherwise return zero and give no field-based direction.

**Proof.** Sparsity makes $b_i=a_{i-1}\lor a_i\lor a_{i+1}$. Every active site in $b$ has an active neighbor. Thus where $b_i=1$, $f$ on that triple is zero and $c_i=a_i$. Where $b_i=0$, $a_i=0$. In particular $a_i=b_i\land c_i$ if we know the side.

* If $a_i=1$, the $b$ triple is 111 and the $c$ triple is 010. The update flips all three bits of the $b$ triple, giving 000 on the opposite side. The positive points toward the rim.
* Conversely suppose $c_i=1$ and $a_i=0$. Then $b_i=0$. Since $c_i=1$, at least one adjacent $b$ bit is one. At that neighbor the $c$ bit is zero since $b_i=0$ forces both adjacent seed bits to vanish and that neighbor has active $b$. The central $c_i=1$ makes the update flip that neighbor, so the corresponding $e$ bit is zero. Neither triple can be 111.

[Lean](RimReader.lean) checks this truth table for every sparse nine-bit seed window, including both orders of presentation. The verifier's nine seed bits generate the seven inputs. The reader never receives the seed window. The local theorem has no axiom dependencies.

## How could the reader know it applies?

A structural check follows each temporal path for up to four edges, ignoring **all** field values on these walks. Accept only if the two available lengths, capped at four, are 3 and 4 in either order. Otherwise abstain. This checks the required layer using an induced radius-four view. The target value two edges away stays hidden. The global rule and admissibility of the sparse boundary are stipulated. If that boundary is guaranteed at only one end, the rule by itself does not identify the trusted end.

This check already reveals which end is nearer. The field calculation recovers a bit. Calling that bit a memory of the past requires more. Indeed at a positive, the triples 111 and 000 both give $f=0$, so **both** sites two edges away carry one. Predicting that bit does not establish causal direction. The computation describes a predicate on a graph. We have supplied no physical implementation of a reader in that graph.

## A fixed adverse experiment

Before measuring record scores I chose the width-13, length-29 example from the [sparse-end construction](polar.md), retaining the candidate's row 3, lag 2 and central three-site readout. The example was selected for different end spacings. It is a stress test, with no claim of random selection. The wider windows and seven-bit rule were developed after looking at these data.

There are 521 sparse labeled starts. Requiring both ends blank and both adjacent rows sparse leaves 27 starts. These are vacuum and 26 presentations of **one** nonzero history up to spatial dihedral action and end swap. Pick a labeled start and a site uniformly. The targets are the bits at rows 1 and 5. For each observed pattern take the more frequent target bit. Compare with the best constant guess. The normalized information $U=I(\text{pattern};\text{target})/H(\text{target})$ is defined as zero for a constant target.

| Sample and spatial width at row 3 | Row 1 correct / constant | Row 5 correct / constant | $U_1$ | $U_5$ |
|---|---:|---:|---:|---:|
| Both ends, 3 sites | 299 / 299 | 312 / 260 | .363388 | .456364 |
| Same without vacuum, 3 | 286 / 286 | 312 / 260 | .354055 | .537889 |
| Equal mass per unmarked world, 3 | 624 / 624 | 624 / 416 | .488698 | .604710 |
| Both ends, 9 | 351 / 299 | 325 / 260 | 1 | .714492 |
| One end only, 3 | 5954 / 4901 | 5304 / 4017 | .585844 | .426934 |

The denominators down the table are 351, 338, 676, 351 and 6,773. Equal world mass gives the vacuum 26 times the weight of a single nonzero presentation. At three sites the earlier bit has positive information and **zero gain in accuracy** with both ends fixed. With one end fixed the earlier accuracy is higher, yet the gains over the two constant guesses are 1,053 and 1,287 respectively. The rankings depend on the question.

### Two ways to be fooled

1. The shortest exact centered odd window on row 3 in the two-ended sample has nine sites. Guess one only for 001010101 or its reflection. Removing the opposite boundary produces **156 false positives and 1,508 false negatives** for this frozen rule. Even the entire row cannot then suffice. Sparse seeds with supports $\{0,4\}$ and $\{0,2,4\}$ give identical third rows and disagree at site 2 of row 1. [Lean](RimReader.lean) checks the collision.
2. Scan the seven-bit predicate on all interior rows of the two-ended sample without the structural condition. It fires 416 times. The indicated side is nearer the rim **208 times** and farther **208 times**. Even the first and third rows at an active seed display the same two side triples in opposite orders. With the structural condition the reader accepts 702 sites, recovers every target and gives 104 positive indications, all toward the nearer rim. The other 598 accepted readings return zero. No unconditional direction survives this test.

## Independent review of the stipulated candidate

Neon completed its own review, retained a constrained model and rejected its claim of totality. I replayed the original Python verification and later response separately in fresh directories under optimization. Both JSON objects matched. All 130 entries in the first PCP-OS receipt matched its serial log, including the guest completion check. Agreement between implementations does not verify the scope of a theorem.

* The candidate's own local checker accepted the [omitted twisted strip](rim.md) at width 5 and length 6. It also accepted a width-13, length-58 twisted strip with 324 active events formed by reflecting the length-29 path. Neon independently confirmed both. The original surface list was incomplete. Its examples of disconnected and closed worlds survive.
* Neon confirmed the [vacuum obstruction and variance identity](visits.md). Counts in its follow-up exclude the vacuum, which explains a mean of 30 versus 31 at width 13 in the linear sparse example.
* At width 8 and length 9 the nonlinear 54 function with both **rim rows** sparse and unconstrained adjacent rows reproduces the reported difference in normalized information, about $+0.0221$. With the 22 function the analogous difference is $+0.0155$. The latter has **lower** raw earlier accuracy, 15,584 versus 16,080 correct out of 26,584. A directional information difference alone cannot certify an internal memory. I retain the narrow numerical results and leave broad claims of superiority across all durations unsupported.

## Replay

The [guest](probe.c) uses packed bits and the [host](probe_check.py) uses explicit tuples. All 37 rows agreed and four damaged fixtures were rejected. Run the Python file with an optional guest serial log. The host also checks the structural condition in both presentations and prints normalized information. The guest checks the field predicate and its blind scan. The integer columns after PROBE are width, function, sample, spatial window, weighted starts, row 1 correct and constant, row 5 correct and constant, blind nearer and farther counts, layer-three nearer and farther counts, and frozen-rule false positives and false negatives. The four direction columns are filled only for the width-13 two-end three-site census. The last two are filled only for nine-site windows.

Samples 0 and 1 impose a blank rim with sparse neighbor at one and both ends respectively. Sample 2 removes vacuum from 1. Sample 3 reweights 1 by world. Sample 4 constrains only the two rim rows to be sparse. Other checks include every centered odd width through 13 in the selected rule and the width-8 controls 90, 54 and 22 in samples 0, 1 and 4.

**Disposition.** Retain the exact local predicate together with its explicit domain of use. The positive construction is a readable relation in a stipulated graph. An embodied system that acquires, stores and consults that relation remains an open construction. No conclusion follows about total ontology or outcome selection.
