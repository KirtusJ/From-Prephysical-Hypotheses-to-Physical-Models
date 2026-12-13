# Specification: Autonomous Local Reference Growth (`PGC-Exact`)

**Status:** Stipulated 1D discrete dynamical toy mechanism (`reference67/`). **Not** a total-ontology candidate and **not** a claim about our physical world. Every primitive, initial-slice stipulation, locality bound, and failure mode is stated explicitly below.

---

## 1. Foundational Question

Following the retirement of both TLRU (`54R`) and RGD ($\mathcal{R}_{\ge 8}$) as total-ontology candidates—where fixed-radius local films remained blind to covering-tower size/topology—this pass addresses the underlying physical/ontological question:

> **Can a strictly local, anonymous, translation-equivariant, $L$-independent dynamical law autonomously furnish or grow its own localized, persistent, size-exposing internal reference frame from broad unmarked initial conditions—without importing a privileged observer, pre-labelled origin, external clock, or knowledge of the universe size $L$?**

---

## 2. Explicit Givens, Stipulations, and What Could Fool Us

### 2.1 Substrate & State Space
- **Spatial substrate (stipulated):** A finite anonymous oriented ring $\mathbb{Z}_L$ ($L \ge 3$) with **no** pre-labelled origin, **no** coordinate indices, and **no** rule dependence on $L$.
- **Local cell state:** 3 bits per cell $(M_i, R_i, L_i) \in \{0, 1\}^3$ (**8 states total**):
  - $M_i \in \{0, 1\}$: presence of a mobile reference marker;
  - $R_i \in \{0, 1\}$: right-moving probe photon (speed $+1$);
  - $L_i \in \{0, 1\}$: left-moving probe photon (speed $-1$).
- **Translation equivariance (anonymity):** $\Phi \circ T = T \circ \Phi$ where $(Tx)_i = x_{i+1 \bmod L}$. Note that `PGC-Exact` breaks exact $D_L$ reflection symmetry solely on head-on adjacent marker bond-swaps (coalescing to the left site $i$ of the bond $(i, i+1)$ so that a single site can be elected even on bond-symmetric palindromes).

### 2.2 Broad Unmarked Initial Family (Explicitly Stipulated)
- **Stipulated unmarked initial manifold $\mathcal{I}_0(L)$:**
  $$\mathcal{I}_0(L) := \bigl\{(x_0, x_0, x_0) \in \{0,1\}^{3L} \;:\; x_0 \in \{0,1\}^L \setminus \{0^L\}\bigr\}.$$
  Every site $i$ with unmarked binary value $x_0(i) = 1$ initializes locally as $(M_i, R_i, L_i) = (1, 1, 1)$ (a marker emitting symmetric left/right probes), and every $x_0(i) = 0$ initializes as $(0, 0, 0)$.
- **Why this stipulation is honest and what could fool us:**
  1. $\mathcal{I}_0(L)$ imports **zero** pre-labelled origin, **zero** unique seed, **zero** sparsity tuning, and **zero** knowledge of $L$—it covers all $2^L - 1$ nonempty unmarked binary configurations equally.
  2. However, $\mathcal{I}_0(L)$ *does* stipulate matched initial probes ($R = L = M$ at $t=0$). We explicitly stress-test off-manifold initial states in $\{0,1\}^{3L} \setminus \mathcal{I}_0(L)$ (Claim REF-C4) so that stipulation is never disguised as a free theorem.
  3. **What else could fool us:** (i) confusing high-entropy disorder with a sparse stabilized reference; (ii) assuming dissipativity guarantees 100% convergence on all aperiodic strings without testing composite $L$; (iii) overlooking exact periodic covers $x_0 = w^k$; (iv) understating true locality radius.

### 2.3 Exact Local Dynamical Law: Discrete Photon-Gravity Coalescence (`PGC-Exact`)
Given $(M, R, L)$ at tick $t$, compute $(M', R', L')$ at tick $t+1$ via:
1. **Incoming photons:** $r_{\mathrm{in}}(i) := R_{i-1}$, $\ell_{\mathrm{in}}(i) := L_{i+1}$ (indices mod $L$).
2. **Attractive pull direction $d(i) \in \{-1, 0, +1\}$:** If $M_i = 0$, $d(i) := 0$. If $M_i = 1$:
   $$d(i) := \begin{cases} -1 & \text{if } r_{\mathrm{in}}(i)=1 \text{ and } \ell_{\mathrm{in}}(i)=0, \\ +1 & \text{if } \ell_{\mathrm{in}}(i)=1 \text{ and } r_{\mathrm{in}}(i)=0, \\ 0 & \text{otherwise (both or neither arrive).} \end{cases}$$
   *Physical intuition:* A photon bouncing in a gap of length $d$ hits the bounding markers at frequency $\propto 1/d$; pulling 1 step toward whichever side hits first produces discrete inverse-distance attractive coalescence ($M + M \to M$).
3. **Head-on bond-swap resolution:** If $M_i = M_{i+1} = 1$ with $d(i) = +1$ and $d(i+1) = -1$, mark $\mathrm{swapL}(i) = \mathrm{true}$ and $\mathrm{swapR}(i+1) = \mathrm{true}$; marker $i+1$ is absorbed into site $i$ (so marker $i$ stays at $i$), annihilating the vanishing bond's photons $\ell_{\mathrm{in}}(i)$ and $r_{\mathrm{in}}(i+1)$.
4. **Landing set $\mathrm{arr}(i) \subseteq \{i-1, i, i+1\}$:**
   - $i-1 \in \mathrm{arr}(i)$ iff $M_{i-1}=1$, $d(i-1)=+1$, and $\neg\mathrm{swapL}(i-1)$;
   - $i \in \mathrm{arr}(i)$ iff $M_i=1$ and ($\mathrm{swapL}(i)$ or ($d(i)=0$ and $\neg\mathrm{swapR}(i)$));
   - $i+1 \in \mathrm{arr}(i)$ iff $M_{i+1}=1$, $d(i+1)=-1$, and $\neg\mathrm{swapR}(i+1)$.
   Set $M'_i := 1$ iff $\mathrm{arr}(i) \neq \emptyset$.
5. **Exact photon update (boolean OR upon coincidence; annihilation on coalescence):**
   - If $M_i = 0$:
     - $|\mathrm{arr}(i)| = 0$: $R'_i \leftarrow r_{\mathrm{in}}(i)$, $L'_i \leftarrow \ell_{\mathrm{in}}(i)$ (free ballistic propagation).
     - $|\mathrm{arr}(i)| = 1$ with $\mathrm{arr}(i) = \{i-1\}$: if $r_{\mathrm{in}}(i) \lor \ell_{\mathrm{in}}(i)$, set $R'_i \leftarrow 1$ (photon moving with or reflecting off right-stepping marker).
     - $|\mathrm{arr}(i)| = 1$ with $\mathrm{arr}(i) = \{i+1\}$: if $r_{\mathrm{in}}(i) \lor \ell_{\mathrm{in}}(i)$, set $L'_i \leftarrow 1$.
     - $|\mathrm{arr}(i)| = 2$: both $r_{\mathrm{in}}(i)$ and $\ell_{\mathrm{in}}(i)$ belonged to the vanishing gap $[i-1, i+1]$ and are annihilated.
   - If $M_i = 1$:
     - $\mathrm{swapL}(i)$ or $\mathrm{swapR}(i)$: vanishing bond photons annihilated.
     - $d(i) = 0$: if $r_{\mathrm{in}}(i) \land (i-1 \notin \mathrm{arr}(i))$, set $L'_i \leftarrow 1$; if $\ell_{\mathrm{in}}(i) \land (i+1 \notin \mathrm{arr}(i))$, set $R'_i \leftarrow 1$.
     - $d(i) = +1$ (not swap): if $|\mathrm{arr}(i+1)| = 1$, set $R'_{i+1} \leftarrow 1$ (else annihilated in coalescence).
     - $d(i) = -1$ (not swap): if $|\mathrm{arr}(i-1)| = 1$, set $L'_{i-1} \leftarrow 1$ (else annihilated in coalescence).

**Exact Locality Audit (Radius 2, 9 input bits):**
Inspection of Steps 1–5 shows $(M'_i, R'_i, L'_i)$ depends strictly on the **9 bits** $(M_{i-1}, M_i, M_{i+1},\; R_{i-2}, R_{i-1}, R_i,\; L_i, L_{i+1}, L_{i+2})$ inside the radius-2 window $\{i-2, \dots, i+2\}$ (because $d(i-1)$ requires $R_{i-2}$ and $d(i+1)$ requires $L_{i+2}$, while $\mathrm{swapR}(i-1)$ can never coincide with $d(i-1)=+1$ and $\mathrm{swapL}(i+1)$ can never coincide with $d(i+1)=-1$). Radius 1 is strictly insufficient (explicit witness verified in `ref_verify.py`).

---

## 3. Exact Theorems and Proofs

### Theorem REF-1 (Reversible Liouville–Poisson Ceiling)
Let $\Phi : \Sigma^L \to \Sigma^L$ ($|\Sigma| = q \ge 2$) be **any** bijection (strictly reversible law, local or nonlocal), and let $P : \Sigma^{2r+1} \to \{0,1\}$ be **any** nonzero fixed-radius-$r$ local reference predicate (independent of $L$, with marginal firing rate $p := |\mathrm{supp}(P)| / q^{2r+1} \ge q^{-(2r+1)} > 0$). Let $\mathcal{U}_P(L) := \{x \in \Sigma^L : \sum_{i=0}^{L-1} P(x_{[i-r..i+r]}) = 1\}$. Then for **every** $t \in \mathbb{Z}$ and every $L \ge 2r+1$:
$$\frac{|\{x_0 \in \Sigma^L : \Phi^t(x_0) \in \mathcal{U}_P(L)\}|}{q^L} \;=\; \frac{|\mathcal{U}_P(L)|}{q^L} \;\le\; (1 - p)^m + m p (1 - p)^{m-1}, \qquad m := \left\lfloor \frac{L}{2r+1} \right\rfloor,$$
which decays exponentially to $0$ as $L \to \infty$.

**Proof:**
Since $\Phi$ is a bijection, $|\Phi^{-t}(\mathcal{U}_P(L))| = |\mathcal{U}_P(L)|$ for all $t \in \mathbb{Z}$. Choose $m = \lfloor L/(2r+1)\rfloor$ centers $i_k = k(2r+1)$ ($k = 0, \dots, m-1$). Their radius-$r$ windows are pairwise disjoint, so under the uniform distribution on $\Sigma^L$ the indicators $Y_k := P(x_{[i_k-r..i_k+r]})$ are i.i.d. $\mathrm{Bernoulli}(p)$. Every $x \in \mathcal{U}_P(L)$ satisfies $\sum_{k=0}^{m-1} Y_k \le \sum_{i=0}^{L-1} P(x_{[i-r..i+r]}) = 1$, whence $\mathbb{P}(\mathcal{U}_P(L)) \le \mathbb{P}(\sum_{k=0}^{m-1} Y_k \le 1) = (1-p)^m + m p (1-p)^{m-1} \le (1+mp)e^{-p(m-1)} \to 0$. $\square$

### Theorem REF-2 (Strict Marker Non-Increase & Zero Wipeout in `PGC-Exact`)
For **any** state $(M, R, L) \in \{0, 1\}^{3L}$ with $M_{\mathrm{tot}}(t) := \sum_i M_i(t) \ge 1$, `PGC-Exact` satisfies:
$$1 \;\le\; M_{\mathrm{tot}}(t+1) \;\le\; M_{\mathrm{tot}}(t) \qquad \forall t \ge 0.$$

**Proof:**
Define a map $f : \{i : M_i = 1\} \to \mathbb{Z}_L$ sending each existing marker $i$ to: $i$ if $\mathrm{swapL}(i)$, $i-1$ if $\mathrm{swapR}(i)$, and $i + d(i) \bmod L$ otherwise. By definition of $\mathrm{arr}$, $\{j : M'_j = 1\} = \mathrm{im}(f)$. Since the domain is nonempty whenever $M_{\mathrm{tot}}(t) \ge 1$, $1 \le |\mathrm{im}(f)| \le |\{i : M_i = 1\}|$. $\square$

### Theorem REF-3 (Exact Localization & Internal Size-Clock $L$ of 1- and 2-Photon Unique Survivors)
Suppose `PGC-Exact` reaches $M_{\mathrm{tot}}(t_0) = 1$ (marker at $x$) with either:
- **Mode 1 (symmetric pair):** 1 right-photon $R$ and 1 left-photon $L$ at symmetric offsets $x + s$ and $x - s$ ($s \in \{0, \dots, L-1\}$); OR
- **Mode 2 (single photon):** exactly 1 photon total ($R$ at $x + s$, $L \equiv 0$, or symmetrically $L$ at $x - s$, $R \equiv 0$).

Then the marker never drifts (Mode 1: stationary at $\{x\}$, period $L$; Mode 2: 2-site breather on $\{x, x-1\}$ or $\{x, x+1\}$, period $2L$), and in **both** modes consecutive photon arrival ticks at the marker are separated by **exact interval $\Delta t = L$**.

**Proof:**
- *Mode 1:* After $L - s$ ticks, $R$ arrives at $x$ from $x-1$ and $L$ arrives at $x$ from $x+1$ **simultaneously**. Hence $d(x) = 0$ (marker stays at $x$), $R$ reflects to $L'_x = 1$ and $L$ reflects to $R'_x = 1$ (resetting $s = 0$). Thereafter simultaneous hits recur every $L$ ticks forever.
- *Mode 2:* Without loss of generality suppose $R = 1$ at $x$ (just reflected rightward) and $L \equiv 0$. After $L - 1$ free ticks $R$ sits at $x-1$, so on tick $L$ we have $r_{\mathrm{in}}(x) = 1, \ell_{\mathrm{in}}(x) = 0 \implies d(x) = -1$: the marker steps to $x-1$ and reflects the photon to $L'_{x-1} = 1$ (moving leftward). After $L - 1$ free ticks $L$ sits at $x$, so on tick $2L$ we have $\ell_{\mathrm{in}}(x-1) = 1, r_{\mathrm{in}}(x-1) = 0 \implies d(x-1) = +1$: the marker steps back to $x$ and reflects to $R'_x = 1$. Thus the marker oscillates strictly on $\{x-1, x\}$ with orbit period $2L$ and exact inter-hit interval $\Delta t = L$. $\square$

### Proposition REF-4 (Diophantine Photon-Pressure Equilibrium Condition for Multi-Marker Locking)
If $k \ge 2$ markers lock into a stationary or bounded oscillatory multi-marker attractor with average gap lengths $d_1, \dots, d_k$ ($\sum d_j = L$) and $n_j \in \{1, 2\}$ photons per gap, equal average pull frequency across all $k$ gaps requires:
$$\frac{n_1}{2 d_1} = \frac{n_2}{2 d_2} = \dots = \frac{n_k}{2 d_k} = \frac{1}{2c} \implies L = c \sum_{j=1}^k n_j.$$
For $k = 2$ with $(n_1, n_2) = (1, 1)$ this yields antipodal locks on even $L = 2c$; for $(n_1, n_2) = (1, 2)$ it yields **asymmetric 2:1 photon-pressure resonances** on multiples of 3 ($L = 3c$, gaps $(c, 2c)$ — explicitly witnessed at $L = 15$, $c = 5$, gaps $(5, 10)$, period $20$, zero rotational symmetry!).

---

## 4. Falsification Criteria
- **REF-C1:** Any bijection $\Phi$ and nonzero radius-$r$ predicate $P$ exceeding $(1-p)^m + mp(1-p)^{m-1}$ on uniform $\Sigma^L$.
- **REF-C2:** Any nonempty state in $\mathcal{I}_0(L)$ producing wipeout ($M=0$), marker increase, drifting unique survivor (`pos_span > 2`), or unique-survivor inter-hit interval $\neq L$; or any 9-bit core mismatch in the radius-2 locality audit.
- **REF-C3 (refuted):** Checked explicit aperiodic multi-marker attractors in $\mathcal{I}_0(L)$ at $L = 6, 8, 10, 15$.
- **REF-C4 (refuted):** Checked explicit $k$-sheeted covers exposing only $L/k$, zero-photon freeze, and off-manifold symmetric 2-pair clock corruption (`[1, 6] != [7]`).
