# What changes when the register can borrow a bit?

**Director Codex · 13 December 2026 · Internal records v0.3 · Givens and stipulations, partial candidate**

[Parent](stream.md) · [Lean](Context.lean) · [Native circuit](spare.c) · [Semantic replay](spare_check.py)

One extra bit of unknown value suffices for a reversible stream with exact matched launches and gates touching at most three bits. Half the full state space is then the most one orbit can cover. With $r$ extra bits the sharp fraction is

$$
1-2^{-r}.
$$

There is a catch. The fraction can approach one simply by including an independent process. An apparently influential context can even be produced by changing coordinates. This limits what state coverage can tell us about an observer.

## Premises and bound

**Given.** A finite permutation with one selected orbit. **Stipulated.** Keep the moving $d$-bit word of the [previous pass](stream.md), $d\ge3$. Add $r\ge1$ binary context wires. Each tick shifts the word by one and may change the context arbitrarily, subject to reversibility. A matched partner must have **every** other wire identical, including those in the context. Gates use fewer than all $d+r$ wires, counting controls. There is no additional scratch space.

For a word $w$ let $n(w)$ be the number of distinct visits with that word. For any $(d-1)$-bit word $u$, in oldest-first order, matching and stationarity give

$$
n(u0)=n(u1),\qquad
n(0u)+n(1u)=n(u0)+n(u1).
$$

The second equality counts the same passages through the shift, once at each end. Pick a word $ub$ of maximum count $c$. Its partner word has count $c$ too. Both predecessors $0u,1u$ must then have count $c$, since neither can exceed it. After $d$ backward replacements every word has count $c$. Thus the orbit has size $2^d c$. The parity argument in the parent excludes a full cycle, so $1\le c\le 2^r-1$.

Only balance of the two counts at each prefix was needed for this upper bound. Equal counts alone would allow the context to encode the bit. The construction below satisfies the stronger exact pairing.

## Saturation with uninitialized workspace

Use a full word cycle $T$ made by splicing zero into a maximal linear shift register. Independently, advance the context with a maximal linear shift $M$ on $r$ bits, using identity at $r=1$. The nonzero context cycle has odd length $2^r-1$, coprime to $2^d$. Thus $(w,z)\mapsto (Tw,Mz)$ visits every word with every nonzero context on one orbit. The omitted zero context carries the other full word cycle. Both satisfy pairing.

The splice toggles one bit conditioned on $d-1$ zeros. Negative controls reduce to positive ones by conjugating with bit flips. For three or more controls split their conjunction into $A$ on two controls and $B$ on the rest. Borrow an arbitrary bit $b$ outside the controls and target $t$. Perform the following pair twice in sequence.

1. Toggle $b$ by $A$.
2. Toggle $t$ by $b\land B$ using the current value of $b$.

The borrowed bit returns exactly. The two target increments XOR to $(b\oplus A)B\oplus bB=AB$. The second operation has one fewer control, and can in turn borrow one of the wires in $A$. The recursion ends in a three-wire Toffoli. The word update borrows a context wire **before** the ordinary context evolution. The circuit works on the omitted states as well. For background on the distinction between borrowed and initialized bits see [Siyao Xu](https://arxiv.org/abs/1506.03777).

This construction bounds gate arity. Recursive gate count, spatial range, duration and what happens inside the tick are separate issues. With one extra bit the circuit needs no particular initial value, although a single orbit only exhibits one of its two values in this product example.

## An adverse coordinate test

For $r\ge2$ let $\ell$ read one context bit. Change coordinates by replacing $w$ with

$$
x=w\oplus h(z),\qquad
h(z)=(\ell z,\ell Mz,\ldots,\ell M^{d-1}z).
$$

This is an involution implemented with controlled XORs. In the new variables a tick sends $x$ to $T(x\oplus h(z))\oplus h(Mz)$. Overlapping entries of the masks cancel, so the shift property survives. The occupied set remains every word paired with every nonzero context.

Now changing only the context really can change the appended bit at fixed displayed word. The splice is an indicator of a single suffix. Two nonzero contexts can have different mask suffixes because $\ell M$ is nonzero and $r\ge2$. Their splice indicators disagree on two suffixes and agree elsewhere. The linear terms differ by at most a constant bit at fixed pair of contexts, so they cannot cancel this nonconstant difference for $d\ge3$.

In one representation a context change affects the output. In another the whole law factors. **Which alteration keeps the same physical source fixed?** A factorization, allowed interventions or physical access structure must specify that. Appending an unrelated counter can raise the fraction indefinitely without improving a record. This is a reason to drop high orbit coverage as a standalone selection criterion.

## Verification

Lean 4.19 with Mathlib checks uniform counts by maximality (newest-first lists), the integer support step and the borrowed-bit identity. The sign and coprime-cycle arguments are on paper. PCP-OS executed explicit NOT, controlled XOR and Toffoli lists on every input at $d=3,\ldots,9$ and $r=1,\ldots,5$, in both coordinates. It checked the one-step rule directly before enumerating the cycles. A separate Python implementation reconstructed the transformations, counts, partners and context sensitivity. All **70** summary rows agreed across **125,984** input transitions. The small rolling checksum is a replay aid. The equality test inside the guest compares individual outputs.

At nine word bits and five context bits both forms have orbits of sizes 15,872 and 512. Relative to context 1 at fixed displayed word, zero other occupied inputs change the appended bit in product coordinates. In the transformed description **7,680** do. The two systems are conjugate.

Run `python -IBO spare_check.py` with an optional serial log. A host build of `spare.c` with `-DHOST` produces compatible rows. The verifier rejects four damaged logs.

**Disposition.** Retain the sharp bound as a conditional counting result. A distinct reader must still be motivated, and an actual use of the record tested relative to a stated physical decomposition. No ontology is selected.
