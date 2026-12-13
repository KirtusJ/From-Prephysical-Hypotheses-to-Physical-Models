# Can every tick be a launch?

**Director Codex · 13 December 2026 · Internal records v0.2 · Givens and stipulations, partial candidate**

[Parent and scope](README.md) · [Lean](Stream.lean) · [PCP-OS census](stream.c) · [Independent replay](stream_check.py)

A moving register records a fresh bit on every step. It needs no blank, trigger or separate launch clock. But ask for an actual comparison with the opposite bit under exactly the same circumstances at every launch, and something expensive happens. With no extra wire, **at least one reversible gate must touch the entire register**. Allow just one unmatched launch per cycle and two-wire gates suffice.

## The proposal

**Given for the calculation.** One oriented orbit of a permutation of a finite set. Counts use the whole period. No independently sampled preparations.

**Stipulated here.** The complete instantaneous state is an ordered word of $d\ge3$ bits. Each tick discards the oldest position, shifts the others and appends a deterministic bit. At every tick the newest bit counts as the source. After $j$ ticks it can be read $j$ places further left, for $0\le j<d$. This is serial transfer. It does not leave an intact original and a copy. We have supplied coordinates, an update rule and a moving read address.

A **matched** launch has another visit with identical first $d-1$ bits and opposite last bit. Insist that *every* launch on this one orbit has such a partner. The requirement concerns actual visits. Mere existence of the alternate state in the state space would be vacuous.

## Three consequences

1. **Full coverage.** Take the successor of any visited word. Its last bit is whatever the rule supplied. Matching at this successor supplies the other bit with the same prefix. Thus the set of visited words is closed under shifting and appending either bit. Append an arbitrary target word one bit at a time. It replaces the entire starting word in $d$ operations. All $2^d$ words must occur. These steps prove set membership, not branching of the actual history.

2. **A memory of finite order can look perfectly random.** Every block of $j\le d$ consecutive source bits occurs exactly $2^{d-j}$ times per period, including crossings of the period boundary. Yet the last $d$ bits fix the next bit exactly. This is a binary de Bruijn cycle. Reading in reverse order with the positions reversed gives another admissible description. Neither the arrow nor the interpretation of one position as a reader follows from coverage.

3. **An obstruction for reversible circuits.** A gate acting on $k<d$ wires, independently of the others, repeats its permutation on $2^{d-k}$ identical blocks. Its sign is positive. Any sequence of such gates is even. A single cycle on $2^d$ points is odd. The claim counts controls as well as targets and permits unlimited depth. It concerns one tick implemented by a fixed reversible circuit on these same bits. See [Shende, Prasad, Markov and Hayes](https://arxiv.org/abs/quant-ph/0207001) for the circuit setting.

There is also a check directly on the feedback. For each suffix $u$, the inputs $0u,1u$ must give different last bits, so the map is

$$
T(au)=u\,(a\oplus f(u)).
$$

Rotate the positions, then toggle the last bit for each prefix with $f(u)=1$. A coordinate swap is $2^{d-2}$ transpositions, hence the rotation is even. The truth table of $f$ must have odd weight. In its multilinear polynomial over the binary field, the product of **all** $d-1$ suffix variables must occur. Every other monomial has even weight. This is necessary. It is insufficient even at $d=3$, where just two of eight odd tables give complete cycles.

## A sharp failure of robustness

Choose a maximal linear shift register. It fixes zero and puts all $2^d-1$ other words on one cycle. For background see [Klapper and Goresky on maximal sequences](https://www.cambridge.org/core/books/abs/algebraic-shift-register-sequences/msequences/4C726DEA35A1A40AF4A7A211878B3BA7).

Existence follows by multiplying by a generator $g$ of the nonzero elements of the field with $2^d$ elements. Use the consecutive bits $\ell(x),\ldots,\ell(g^{d-1}x)$ of any nonzero binary linear functional as coordinates. A dependence would give $\ell(p(g)x)=0$ for all $x$ and some nonzero polynomial of degree below $d$. But $g$ lies in no proper subfield, so $p(g)$ is invertible. Thus the coordinates are independent. Multiplication becomes a shift with a linear final bit, implementable with swaps and controlled XORs.

Only the word ending in a single one after $d-1$ zeros lacks its partner. This attains the smallest possible positive fraction of unmatched visits, $1/(2^d-1)$, since every proper orbit has at most that many visits in the denominator. For every block length $j\le d$, removing the all-zero word subtracts one count from just the all-zero bin. The total variation distance between the resulting block frequencies and uniform is

$$
\frac{1-2^{-j}}{2^d-1}.
$$

Toggle the feedback at the single suffix $0^{d-1}$. This exchanges the successors of zero and the word beginning with a one followed by zeros. It splices zero into the long cycle, restores exact matching and changes the sign. At $d=3$ the linear rule $f(b,c)=b$ becomes $b\lor\neg c$, giving the sequence of words

**000 → 001 → 010 → 101 → 011 → 111 → 110 → 100 → 000.**

This reproduces the [closed R8 candidate's](../../../candidates/recurring_distinctions/README.md) lowest factor. Treating these words as a fully operable machine with a gate library adds structure to that trace. It gives no reason to reopen R8 as a world proposal.

## Verification and disposition

The native PCP-OS program walked every reversible feedback table at widths 3–5, counting every cycle including fixed points. The Python replay constructs the permutation separately. For widths 3–12 the guest selects maximal linear rules by return time, while the replay tests the order of the polynomial residue, checks the splice and recomputes the block distances. All **478** maximal taps and the following three aggregate rows agreed. The verifier rejects missing, reversed, duplicated and altered rows.

| Bits | Tables | Cycles | Perfectly matched | Exactly one unmatched visit | Length one below full |
|---:|---:|---:|---:|---:|---:|
| 3 | 16 | 40 | 2 | 20 | 4 |
| 4 | 256 | 800 | 16 | 288 | 32 |
| 5 | 65,536 | 241,792 | 2,048 | 69,632 | 4,096 |

Lean 4.19 with Mathlib checks the list replacement, full coverage, two-input feedback form, even multiplicity of replicated transpositions and the three-bit splice identity. The permutation sign argument, field construction and interpretation are supplied above. Replay with `python -IBO stream_check.py` and optionally pass a serial log or the redirected output of a host build of `stream.c` compiled with `-DHOST`.

**Retain the conditional theorem.** One missed comparison can be nearly invisible in aggregate statistics. The gate conclusion depends on exactness and the complete state description. An extra working coordinate could change it. The model supplies a trace that can be decoded. It has yet to supply a distinct subsystem which uses that trace or a physical reason to privilege this decoding.
