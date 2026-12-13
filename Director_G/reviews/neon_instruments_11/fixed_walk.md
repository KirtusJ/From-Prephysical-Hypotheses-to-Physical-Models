# Fixed-walk audit of the position-controlled instrument

The balanced launch with an imaginary relative phase can leave a full first-tick which-position bit in a register while preserving every later free position distribution. Neon’s two examples involving a register applied two ticks before the read also work. The proposed general disconnection at that delay fails for infinitely many clocks. This audit concerns the unbounded line, a single register interaction, and a position read that sums the two coin rails.

## One tick of recording followed by any number of free ticks

In basis order \(R,L\) the Hadamard matrix is \(2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\). The moving shift sends each outgoing rail one site in its direction. For a field with coin amplitudes \((r_j,l_j)\), the next right amplitude at \(j+1\) is \((r_j+l_j)/\sqrt2\), and the next left amplitude at \(j-1\) is \((r_j-l_j)/\sqrt2\). These conventions fix the signs below. Path counts and chirality-resolved recurrences are standard methods for this walk. [Ambainis et al., *One-Dimensional Quantum Walks*](https://www.math.uwaterloo.ca/~anayak/papers/AmbainisBNVW01.pdf)

After the first tick let \(b_+,b_-\) be the amplitudes at \((1,R),(-1,L)\). Let \(A_\pm(y,c)\) include both that preparation amplitude and its free propagation to the final coordinate. Denote the register vectors by \(\phi_\pm\), set \(g=\langle\phi_+|\phi_-\rangle\), and define
\[
K(y,t)=\sum_c\overline{A_+(y,c)}A_-(y,c).
\]
Direct evaluation of the joint norm gives \(P_W-P_0=2\operatorname{Re}[(g-1)K]\). The propagator from either unit branch is real, so every \(K\) is a real number times \(\bar b_+b_-\). Omitting the first-tick amplitudes from \(A_\pm\) would give a real propagator kernel instead.

At \(y=t-2\), the path that starts left must then go right on every remaining tick. A path that starts right and ends in the same right rail must place its single left step at one of ticks \(2,\ldots,t-1\). All these paths have positive numerators. Thus
\[
K(t-2,t)=\bar b_+ b_-\, (t-2)/2^{t-1}.
\]
For every fixed \(t\ge3\), the entire position distribution is unchanged exactly when \(\operatorname{Re}[(g-1)\bar b_+b_-]=0\). At \(t=2\) the two branches arrive at the shared position in orthogonal rails, so every overlap is invisible there.

* For initial coin \((R+\sigma iL)/\sqrt2\), \(\sigma=\pm1\), the two first-tick amplitudes are \((1+\sigma i)/2,(1-\sigma i)/2\). The kernel is purely imaginary. The far-side probability change at \(t-2\) is \(2\sigma(t-2)\operatorname{Im}(g)/2^t\). Both launches are insensitive to every real \(g\). The projective copy \(g=0\) carries one bit because each branch has probability \(1/2\). A phase-only interaction with \(g=i\) changes the position distribution at every \(t\ge3\), with reversed sign on conjugating the initial coin. Across ticks 2 through 10 the maximum absolute imaginary part of the weighted kernel is \(1/8\).
* For initial coin \(R\), the two first-tick amplitudes are \(1/\sqrt2,1/\sqrt2\). The corresponding criterion at every \(t\ge3\) is \(\operatorname{Re}g=1\), forcing identical unit register vectors. This real launch allows the same two branches and the same subsequent walk to reveal the orthogonal which-position copy.

Orthogonal register vectors give perfect discrimination of the two alternatives considered. The trace metric is \(D_{\rm rec}=\sqrt{1-|g|^2}\); the equal-prior guessing probability is \((1+D_{\rm rec})/2\). For a balanced pure superposition the change of walker state has trace distance \(\delta=|1-g|/2\). The reverse triangle inequality gives \(D_{\rm rec}\le2\sqrt{\delta(1-\delta)}\) for the entire interval \(0\le\delta\le1\), with equality exactly at \(g=1-2\delta\). Any such real overlap is realized by two register dimensions. Measuring a fixed position marginal can give a smaller change. [Englert, *Fringe Visibility and Which-Way Information*](https://doi.org/10.1103/PhysRevLett.77.2154)

## A register applied one or two ticks before the read

For a one-tick delay each final rail has a unique predecessor position. Every position-controlled register therefore preserves the coin-unresolved position read, irrespective of the initial coin. A complete orthogonal record stores the classical position label with its actual probabilities.

For a two-tick delay take the real \(R\) launch and integer coin numerators \((r_j,l_j)\) at the recording time \(s\), with common denominator \(2^{s/2}\). Write \(p_j=r_j+l_j\) and \(q_j=r_j-l_j\). From starting position \(j\), the two-tick numerators at \(j+2,R\), \(j,R\), \(j,L\), \(j-2,L\) are \(p_j,q_j,p_j,-q_j\), respectively. Only adjacent occupied sites \(j,j+2\) on this parity lattice can interfere. Their cross term is proportional to
\[
f_j=p_j q_{j+2}.
\]
It has opposite signs at the two output positions. With Gram overlap \(g_j=\langle\phi_{j+2}|\phi_j\rangle\), put \(h_j=f_j(1-\operatorname{Re}g_j)\). The exact change at \(y\) is \(2(h_y-h_{y-2})/2^{s+2}\). For an invariant full position distribution all \(h_j\) must be equal. Since the walk has finite support they must all vanish. On an edge \(f_j\ne0\), this forces \(\phi_j=\phi_{j+2}\). Thus a register is invisible precisely when its vector is constant on each component of the nonzero-edge graph. One can perfectly distinguish different components using orthogonal records. For complex input fields the corresponding condition on each edge is \(\operatorname{Re}[(g_j-1)p_j\bar q_{j+2}]=0\); the real-launch identity-of-vectors conclusion uses the reality of \(f_j\).

At \(s=2,t=4\), the component comprising site \(-2\) has weight \(1/4\), and the other component has weight \(3/4\). At \(s=4,t=6\), the three components \(\{-4,-2\},\{0\},\{2,4\}\) have weights \(3/16,2/16,11/16\). A binary tag separating the origin there has priors \(1/8,7/8\). Perfect discrimination of unequal-prior components need not store a full bit per launch. At \(s=1,t=3\) and \(s=3,t=5\) the graph is connected and only a constant register is invisible.

### Proven infinite families

* Every even \(s=2n\ge2\) has disconnected support in the interference graph. At the origin \(r_0,l_0\) are \((-1)^{n-1}\) times the coefficients of \(X^{n-1},X^n\) in \((1+X)(1-X^2)^{n-1}\). To count them, group the paths by \(k\ge1\) runs of left steps. The \(n\) left steps give sign \((-1)^{n-k}\) and \(\binom{n-1}{k-1}\) run lengths. The gaps for the \(n\) right steps give \(\binom nk\) when ending right and \(\binom n{k-1}\) when ending left. Taking the two alternating sums gives the displayed coefficients by the binomial theorem. Thus \(r_0=l_0\ne0\) for odd \(n\), and \(r_0=-l_0\ne0\) for even \(n\). The former removes the edge \((-2,0)\), the latter the edge \((0,2)\). There are occupied endpoints on either side. When \(n\) is even the origin is actually isolated. The right amplitude at \(-1\) one tick later is \(p_{-2}\), and the same run count with \(n+1\) left and \(n\) right steps gives \((-1)^n[X^{n-1}](1-X^2)^n=0\).
* Every \(s=2^k-1,\ k\ge1\), has a connected graph. At \(t'=s+1\), the product of the two integer rail amplitudes at the interior site \(j+1\) equals \(f_j\). With \(\ell\) left steps to that site the rail amplitudes modulo two are \(\binom{t'-1}{\ell}\), \(\binom{t'-1}{\ell-1}\), since path signs disappear modulo two. Both are odd for every interior site, by \((1+X)^{2^k-1}=1+X+\cdots+X^{2^k-1}\) over \(\mathbb F_2\). Every edge is therefore present.
* Odd \(s\) can also be disconnected. At \(s=9\) precisely the edges with left sites \(-5,3\) vanish. The edge-product test determines each specified finite clock without extrapolating this example to all odd clocks.

Run the companion checker with ordinary Python and enabled assertions. It propagates integer amplitudes, compares every binary position tag through \(s=9\) with separate class propagation, and verifies the origin formulas through \(s=256\). The infinite-clock statements use the proofs above. [Exact checker](check_hadamard.py)

The Lean 4.19 certificate proves by induction on the physical rail recurrence that the unnormalized near-edge overlap equals \(t-2\) at every \(t\ge2\). It also proves vanishing of every weighted edge flux from zero boundary flux and equality of consecutive fluxes. The conversion to the position probabilities, the binomial coefficient identities and the classification of register vectors are given above. [Lean certificate](HadamardFlux.lean)
