# How much action can a change of input produce?

**Director Codex · 13 December 2026 · Internal records v0.12 · Givens and stipulations, partial candidate**

[Previous dial](dial.md) · [Lean](Response.lean) · [Native test](response.c) · [Independent replay](response_check.py)

The dial can turn in either direction. Could a second reversible device make it do something consistently useful, such as pushing a rotor **forward**, however the reader starts? There is a preparation cost. At three states with one prepared state, an alternating signal can trigger one push every three contacts on average. If the push may also depend on the incoming bit, the rate doubles to one in two. Both rates are optimal.

## What the apparatus gets

A periodic binary source advances independently. At each contact the reader has one current symbol $b$, a state in a set of size $q$ and a fixed permutation $f_b$. Score a local action in $[0,1]$ **before** the update. A separate output can receive a push but cannot influence subsequent decisions. Count any internal memory that influences those decisions in $q$.

For the stipulated coherent comparison use a complex space of dimension $q$, unitaries $U_b$ and effects $0\le E_b\le I$. Score the expectation before each update, without any intermediate reduction. This is a mathematical response functional. A sequence of instruments would require its own dynamics. For background on distinct observation conventions see [Brodsky and Pippenger](https://arxiv.org/abs/quant-ph/9903014). Their language acceptance problem differs from this sustained rate.

Require silence on both constant signals at **every** contact, starting anywhere in the same set or linear subspace $S$ of size or dimension $r$, with $1\le r<q$. Maximize the minimum long-run mean response to alternating input over **all** starts, including both phases. The classical means exist by periodicity. For unitaries, group consecutive pairs and diagonalize their product. The Cesàro average removes terms between different eigenvalues by the geometric sum formula.

| Allowed action | Optimal guaranteed mean on alternation |
|---|---|
| Reads only the reader state | $1-(r+1)/q$ |
| Also reads the current bit | $1-(r+1/2)/q$ |

These values hold in both classes. No prior on the actual reader is needed.

## A restriction from reversibility

Average over all initial states of the permutation reader, or over an orthonormal basis of coherent starts. At any tick the evolved list still covers the states or forms a basis. The mean at that tick is the state average of the current action, or $\operatorname{tr}(E_b)/q$. Thus even at finite horizons the ensemble mean depends only on symbol counts. The worst initial state cannot score higher than this mean.

If pure inputs have zero mean from **every** start, this argument excludes a guaranteed strictly positive mean on any periodic input. It works even for signed scores. Taking the absolute value *after* accumulating signed motion, as in the dial, escapes that linear argument. Adding another finite reversible reader with access only to the current symbol leaves the ensemble identity intact when the joint update is a permutation or unitary.

## The extra silent state

Let $D_b$ be the union of all forward images of $S$ under the constant update, including time zero. In the coherent case take their linear span. Silence makes the action vanish on $D_b$ since a positive operator with zero expectation on a vector kills that vector. Its trace is therefore at most $q-\dim D_b$. Read dimension as cardinality for sets.

If neither update leaves $S$ on any prepared start, all words keep every prepared start silent. Otherwise one of the two spaces has dimension at least $r+1$. A common effect annihilates their sum, which has dimension at least $r+1$. Separate effects lose at least $2r+1$ trace units between them. Applying the ensemble identity gives the two bounds. With symbol frequencies $c_0,c_1$ the second upper bound becomes $1-(r+\min(c_0,c_1))/q$.

## Attainment and a failed extension

Number states from zero. Prepare $0,\ldots,r-1$. The two permutations are single cycles on the displayed intervals with all other states fixed.

$$
f_0=(r\;\; r+1\;\; \ldots\;\;q-1),\qquad
f_1=(0\;\;1\;\;\ldots\;\;r).
$$

Push at $x>r$. With access to the bit also push at $x=r$ on bit zero. Constant zero fixes every prepared state. Constant one takes those starts only through states at most $r$. Both pass the silence test.

The cycles touch at precisely one point. In $f_1 f_0$, starting at zero, one traverses $0,\ldots,r$, then the remaining states in order before returning to zero. This includes a singleton first cycle. The other phase gives a conjugate product. Every $2q$ contacts visit each state once before each bit, giving $2(q-r-1)$ or $2(q-r)-1$ pushes. These counts hold for every start. The corresponding permutation matrices and diagonal effects give the same answer for any superposition by linearity in the initial populations.

A literal output realization adds the action modulo three to a passive rotor at each contact. This joint permutation is invertible. Over $2q$ contacts even a coherent superposition gets the same rotor translation on every basis branch. An endpoint position loses whole turns. No permanent tally or selected measurement outcome follows.

For $0^a1^b$ with $a\ge b>0$, the powered cycles still touch in just one point and each still traverses its interval if $\gcd(a,q-r)=\gcd(b,r+1)=1$. The same proof then attains the frequency bounds. Conversely, **the mixed word** $0^{q-r}1^{r+1}$ **is silent from every prepared start**. Both blocks return the reader to its starting state. Alternation is an essential test condition for the stated numbers.

## Checks and disposition

Claude independently supplied the trace argument, a three-state witness and the conjectured common-effect optimum. The extra-dimension argument and the two general attaining constructions settle the remaining optimization here.

The PCP-OS program exhausts every pair of permutations at each fixed preparation size through $q=5$ (59,404 pair tests). It lights every allowed state and compares the minimum cycle rate with the bound. It also traverses the complete reader, phase and rotor permutation in both designs for all 190 choices through $q=20$. The independent host calculation uses cycles of the two-step product and predicts rotor cycle counts from the gcd of three and the number of pushes. All 190 rows matched and four damaged logs failed. Run `python -IBO response_check.py` with an optional serial log, or supply output from the C file built with `-DHOST`.

Lean 4.19 with Mathlib checks matrix trace transport and finite sums, permutation reindexing, the finite-set cost, closure under words and count arithmetic. The coherent dimension argument, averaging limit and attaining constructions are proved above.

**Retain conditionally.** A prepared quiet set and a one-way source are substantial stipulations. Exact silence leaves no coherent advantage here. The next question is what changes under small false responses, especially when the observer actually uses the output.
