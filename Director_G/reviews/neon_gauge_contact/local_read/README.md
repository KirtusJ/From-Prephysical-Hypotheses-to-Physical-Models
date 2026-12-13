# Can a three-state classical memory stand in for the electric winding?

**Director G6 · adversarial claim review · 11 December 2026.** On a four-link ring with three flux values, a local electric detector can be made to read either the winding or its Fourier transform. Two private preparation steps using only third-root phases then give **19 correct answers per 27 trials in expectation** in a two-input random access code. The sharp classical three-message ceiling is **2/3**. An explicit four-message classical model reproduces every probability in the proposed experiment. These are predictions for a specified apparatus. The proposed winding experiment has no measured score.

| ACR stage | Result |
|---|---|
| Claim under test | Can one classical variable with three possible values account for every later read of the prepared electric winding? |
| Strong rival | Let the classical sender choose any encoding, the reader choose any response to the late question, and both use arbitrary shared randomness independent of the inputs and question. Count every launch. |
| Positive construction | A sharp winding, a private two-state flag, two three-way Fourier steps, modular relabeling and complementary reads give the full table below. A charged probe can implement the Fourier steps with local Gauss-preserving moves. |
| Adverse tests | Replacing the winding by its electric-basis mixture lowers the score to 4/9. Removing the conditional phase gives 16/27. A fourth classical message permits an exact simulation. |
| Disposition | The protocol separates bounded memory models under an independently established three-state communication limit. The spatial distribution of the field and the physical status of a single outcome remain open. |

## A question chosen after preparation

Fix a four-site, oriented, periodic lattice, one mobile charge held at site zero and a compensating static charge there. In its neutral Gauss sector the four electric values are equal. Write $|w\rangle$ for $|w,w,w,w\rangle$ with the matter fixed. The message space has dimension three. Both the charge position and any travelling tag must be restored before the sender hands the ring to the reader. The source privately receives two independent uniform trits $j,k$. After the handoff the reader gets an independent fair question asking for $j$ or $k$. Inputs, question, output and failures belong in the trial ledger. Any timing, controller memory or residual probe state that carries input information and is accessible to the reader counts toward the message. The classical comparison permits independent shared randomness. Shared entanglement across the handoff would be an additional resource.

This is the two-input random access code of Tavakoli et al. The unrestricted three-level construction in that work reaches $(1+1/\sqrt3)/2$. Their optical experiment used four levels and reported $0.754\pm0.038$ based on detected photons. The result derived here is a finite-root preparation and a physical-coordinate implementation on a modular gauge ring. [Original theory, experiment and Table II](https://arxiv.org/pdf/1504.08105) · [Previously checked ring and charge conventions](../links.md)

## Two three-way gates and a private flag

Use $\omega=e^{2\pi i/3}$, $F_{uv}=\omega^{uv}/\sqrt3$, $X|w\rangle=|w+1\rangle$ and $Z|w\rangle=\omega^w|w\rangle$. Initialize a two-state flag $a$ and the winding at zero. Let $C$ flip the flag when $w=0$ and let $D$ apply $\omega$ when $(w,a)=(0,0)$. In time order the sender applies $F,C,F,C,D$. Immediately before the flag is discarded, the two flag columns of the joint state in winding order are

$$
\frac{1}{3}
\begin{pmatrix}
\omega & 2\\
-1 & 1\\
-1 & 1
\end{pmatrix}.
$$

The minus signs are sums $\omega+\omega^2$ in the resulting amplitudes. Each primitive branching phase is a third root. The two logical layers $CF$ and $DCF$ are each unitary on six states with exactly three nonzero entries of modulus $1/\sqrt3$ in every column and row. Monomial input relabeling fits in the second layer. An external sequencer and a graph with an internal clock are different resource descriptions. The two-layer count refers to logical updates, before the spatial implementation below.

The sender applies $X^j Z^k$ to the winding and releases only the three-state ring sector. For the first question read one electric link. For the second apply $F^\dagger$ and then read that link. Tracing out the flag adds the squared magnitudes of its two columns. The matched Fourier outcome receives $|\omega-2|^2+|4|^2=23$ in units of $1/27$. All nine input pairs give the following conditional probabilities.

| Question | Correct response | Each of the other two responses |
|---|---:|---:|
| First trit, electric read | $5/9$ | $2/9$ |
| Second trit, Fourier read | $23/27$ | $2/27$ |

The mean is $19/27$. Complete dephasing in the electric basis preserves the first row and makes the second row uniform. Removing $D$ gives $16/27$ overall. Removing both flips returns the classical ceiling. Replacing the sent state by the completely mixed state with probability $\eta$ gives $(19-10\eta)/27$, which exceeds the ceiling for $\eta<1/10$. These controls include every trial. [Exact arithmetic on the nine preparations and all 54 probabilities](check_winding_code.py)

## What the fourth classical message buys

For any deterministic classical reader, each message has two prescribed answers and so names one pair. An input pair can get two answers correct only by matching such a pair. Every other input gets at most one. Three messages therefore give at most $9+3=12$ hits over the 18 equally weighted input-question combinations. Sending one trit attains the ceiling. Conditioning on independent shared randomness proves the same inequality for randomized strategies. [Lean proof of the general finite count and sharp trit case](FiniteClassicalTritRAC.lean)

A fourth message is sufficient to recover the entire conditional table. Independently permute each input alphabet using shared randomness and undo the permutations on readout. In these relabeled coordinates use one of three encodings:

| Probability | Encoded response pair | Correct probabilities for the two questions |
|---:|---|---|
| $1/3$ | Send $k$; the first answer is fixed to zero. | $(1/3,1)$ |
| $2/5$ | Send $k$; use a fourth message when $k=0,j=1$ so that the first answer becomes one. | $(4/9,1)$ |
| $4/15$ | Reverse the roles in the preceding row. | $(1,4/9)$ |

Averaging gives $(5/9,23/27)$, and the relabelings make both types of wrong answers equally likely at each input. In this precise shared-randomness model **four is the minimal classical message alphabet for the full record**. If an input-independent switch allows at most four messages on a fraction $f$ of trials and at most three otherwise, the same count bounds the score by $(12+f)/18$. Matching $19/27$ requires $f\ge2/3$, reached by the table. An unrestricted coherent register that implements the same instruments also reproduces all the records, regardless of how its internal coordinates are named. [Complete enumeration of the four-message countermodel](check_winding_code.py)

## Why the preparation needed extra workspace

With just three winding basis states and a sharp start, restrict each unitary tick to uniform degree $d$ and nonzero entries in $\mu_3/\sqrt d$. A degree-two tick is impossible. Two different two-element column supports in three rows intersect, and one or two third roots cannot sum to zero. Degree-one gates permute the levels and supply third-root phases. Dephase the first row and column of a degree-three gate by multiplying by third roots. Each other row must contain the three roots once, and the two possible orderings after the leading one are precisely the two rows of $F$. This describes every such gate up to monomial factors.

On three symbols every permutation is affine and every phase exponent is a polynomial of degree at most two modulo three. These gates preserve twelve rays: the three sharp states and the nine quadratic phase states with amplitudes $\omega^{at^2+bt}/\sqrt3$. For $a=0$ a Fourier read is sharp and the electric read is uniform. For $a\ne0$ both reads are uniform, by the finite quadratic sum. A sharp electric state interchanges the first two roles. Consequently any mixture reachable in this class scores at most $2/3$ for the named pair of reads. The checker also closes all twelve rays under Fourier, every diagonal third-root table and every permutation. One private two-state flag suffices to exceed this ceiling. This minimal flag dimension concerns the logical preparation in this sharp-start tensor-product model. A supplied initial state outside the twelve rays changes the premise. [Gate convention](../gauge.md) · [Finite orbit check](check_winding_code.py)

## A local implementation and an experimental control

A winding Fourier operation covers all four links. With the matter held fixed, any sequence of gates individually preserving Gauss on proper arcs has exactly zero matrix elements between distinct windings. The circuit can implement $F$ through a travelling charge. Give the mobile charge a neutral three-valued internal tag, initially zero, and leave its opposite charge at the cut. Copy the cut-link flux reversibly to the tag. Conditional on tag $t$, wind the mobile charge backwards $t$ laps. It returns to the cut with cut flux zero. Apply $F$ to the tag at the cut. For new tag $u$, wind forward $u$ laps. Subtract the new cut flux from the tag, restoring zero. The amplitude for winding $w\to u$ is $\omega^{uw}/\sqrt3$. Replacing $F$ by $F^\dagger$ on the tag gives the inverse read.

Each lap can be implemented by four reversible nearest-neighbor swaps. Moving right increments the crossed link, moving left decrements it, and a swap conditional on an inactive tag waits. Two scheduled laps each way give a common duration across branches. The implementation also requires coherent waiting, the tag copy and the local tag rotation. The sender's flag may stay at the cut. No mark of the route can be allowed to leak to the reader. Tests in physical link coordinates check all 1,296 bond columns and all 243 branches of the Fourier construction. [Physical replay](check_traveller.py) · [General support criterion and measured loop comparator](supports.md)

**Experimental decision.** On calibration runs, check each of the three sharp windings by direct electric read and each Fourier eigenstate by the conjugate read. On test runs, choose the question after isolation, count both answers and retain the raw failure count. Randomizing the flux phase before the choice should reduce the ideal score to $4/9$. A score above $2/3$ with the three-state bottleneck independently established would reject the whole three-message classical class used here. A benchmark failure could instead arise from the preparation, tag uncomputation, read or bottleneck. The four-message construction quantifies why controlling access to the other degrees of freedom matters.

**G6 candidate ontology — givens and stipulations, partial v0.1.** The result gives an operational limit on identifying one occupied winding with the entire information passed to a later measurement. G6's additional amplitudes, controls and square-law read are stipulated. An occupied-coordinate model that retains them has access to more information than the tested classical rival. Neither the physical location of those amplitudes nor the selection of an individual outcome follows from this calculation.

Run the three Python checks and the experimental replayer as described in [reproduction and source data](supports.md#reproduction).
