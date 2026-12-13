# G6 candidate ontology — givens and stipulations, partial v0.1

## How much can the order of two local updates change a definite history?

Let the joint vertex have two binary coordinates. On each wing, label the coordinate before its local update by 0 and after it by 1. In four separate preparations and reads, the square-law probabilities are

$$
p_{xy}(a,b)=\tfrac14[1+(-1)^{a+b+xy}t],\qquad x,y,a,b\in\{0,1\}.
$$

The sharp calculation below covers $1/2\le t\le1$. Ordinary quantum preparations in this interval require $t\le1/\sqrt2$. The upper part is useful for testing the probabilistic bound. Assume that in a hidden history the spectator coordinate stays fixed. If A updates first, the hidden endpoint tuple $(a_0,b_0,a_1,b_1)$ must have the indicated $00,10,11$ marginals. If B updates first, it must have the $00,01,11$ marginals. Assigning these three marginals in each order extends the single-context square rule. No trial measures these four entries without an additional instrument.

Write $P,Q$ for the two endpoint laws and $D=\tfrac12\sum_h|P(h)-Q(h)|$. This compares joint histories. The final coordinate distribution is exactly the same in both orders. A first-order kernel here may depend on the entire occupied pair, the setting and the evolving wave. It may use fresh noise, but its conditional distribution given the middle vertex cannot also depend on the preceding vertex. Pre-shared noise that remains predictive after conditioning on the middle vertex is additional memory.

| Table | Least $D$ with history dependence | Least $D$ with first-order kernels |
|---|---:|---:|
| Classical CHSH boundary, $t=1/2$ | 0 | $1/6$ |
| Finite real signed circuit, $t=5/8$ | $1/4$ | $35/104$ |
| Two-qubit quantum optimum, $t=1/\sqrt2$ | $\sqrt2-1$ | $4-5\sqrt2/2$ |

### Histories that may retain the past

Set $e=(1-t)/2$. Let $U,M,W,V$ be the error bits for contexts $00,10,01,11$, respectively. For example $U=a_0\mathbin{\rm xor} b_0$ and $V=1\mathbin{\rm xor}a_1\mathbin{\rm xor} b_1$. The four errors always have **odd parity**. Under $P$, each of $U,M,V$ has probability $e$ of being one. For the missing $01$ test to win, at least one of those three has to fail. So $P(W=0)\le3e$ whereas $Q(W=0)=1-e$. Thus $D\ge1-4e=2t-1$.

Attain equality by assigning probability $e$ to a failure at each of the three visited contexts, disjointly, and $1-3e$ to failure at the missing context. Choose the remaining global bit sign fairly. This law has the three required marginals and the two orders differ only in their weights for missing-context errors. Its implementation needs at most one extra bit: retain the initial error through the second update, then sample the final error from the indicated conditional distribution. Fresh sampling randomness and access to the joint vertex are stipulated. At $t=1/2$ the resulting single, order-independent law is the uniform distribution on the eight signed assignments failing exactly one CHSH condition.

More generally for a consistent binary no-signalling table the minimum is its contextual fraction. The pointwise minimum of any two order laws is a common subprobability on four predetermined outcomes. Conversely, subtract a largest compatible subprobability from every marginal, and extend the remaining three edges in each order separately along its tree of pair marginals. Zero-mass fibers are irrelevant. This achieves the overlap. In the binary CHSH scenario the fraction is $\max(0,(S_{\max}-2)/2)$ with signs optimized. The quantitative conclusion with history allowed follows from this established Bell geometry. Aaronson proved a related incompatibility of indifference and hidden transition commutativity. [Bierhorst, Theorem 2.2](https://arxiv.org/pdf/1511.04127) · [Abramsky, Barbosa and Mansfield](https://arxiv.org/abs/1705.07918) · [Aaronson](https://arxiv.org/pdf/quant-ph/0408035)

### First-order kernels have a larger minimum

Use the event $A=\{M=0,W=1\}$. Under $Q$, its probability is at most $e$. Under $P$, condition on a particular winning middle vertex $(a_1,b_0)$, of mass $(1-e)/2$. The chance that $U=1$ in that fiber is at most $r=e/(1-e)$ because $P(U=1,b_0)=e/2$. The same bound holds for $V$ using $a_1$. First-order sampling makes $U,V$ independent conditional on that full middle vertex. By parity, $W=1$ there exactly when $U=V$. For independent bits of error probabilities $p,q\le r\le1/3$, their agreement probability $(1-p)(1-q)+pq$ is minimized at $p=q=r$. Summing over the two winning middle vertices gives

$$
D\ge (1-e)[(1-r)^2+r^2]-e
=1-4e+\frac{2e^2}{1-e}
=\frac{t(3t-1)}{1+t}.
$$

The bound is sharp. Begin with the specified initial pair. If its error bit is one, choose the next error to be zero. If it is zero, choose a new error with probability $r$. Repeat for the next update with fresh randomness. The bit error probability remains $e$, and an update changes only its own vertex. In the first order the error chain is $U,M,V$, in the other it is $U,W,V$. The fair global orientation gives unbiased bits. If $U\ne V$, parity gives $M=W$ and both endpoint probabilities agree. For $U=V$, the first law assigns at least as much mass to $M=0,W=1$ as the second. For $U=V=0$ this uses $(1-2e)^2/(1-e)\ge e$ in the indicated range. For $U=V=1$ the second mass there is zero. The opposite difference holds after exchanging $M,W$. Hence the event bound is the full TV distance. This proof puts no label symmetry on competing first-order kernels. [Exact enumeration](check_records.py) · [Native wave and kernel replay](check_order.py) · [Lean parity, agreement and scalar bound](OrderBounds.lean)

**What memory must preserve.** To reach the unrestricted minimum the three visited error events must be disjoint: otherwise their odd-parity probability is strictly below $3e$. In each winning middle fiber the two endpoint errors then have marginals $r,r$ with joint-one probability zero. Their conditional mutual information, in bits per launch averaged over the middle vertex, is exactly
$$
(1-e)\,[2h_2(r)-H(1-2r,r,r,0)].
$$
At $t=1/\sqrt2$ it is about 0.04408 bits; at the classical boundary it is 0.18872. This is residual predictive information, not an integer memory size or heat dissipated by an apparatus. The one-bit construction supplies an upper bound on the extra retained register.

### Which ingredients can the finite carrier supply?

For $t=1/\sqrt2$, take one Bell pair. Alice's axes are $Z,X$ and Bob's are $(Z+X)/\sqrt2,(Z-X)/\sqrt2$. The checker prepares the initial coordinate frame with an eighth-root phase and applies commuting updates $H$ on Alice and $HZ$ on Bob. It calculates all 16 probabilities from gate amplitudes. For $t=5/8$, a second preparation uses only real Hadamards, signs and permutations. Two private spectator bits give a logical qubit whose $X,Z$ means are both $5/8$. Encode its $0,1$ levels as the Bell states $\Phi^-,\Psi^+$. On this code $ZZ=-XX=Z_{\rm logical}$ and $XZ=ZX=X_{\rm logical}$. Measuring $Z$ or $X$ on each signal qubit gives probabilities $13/32$ and $3/32$ exactly. The first-order bound in that row concerns the two signal bits. Keeping additional source bits as part of the occupied vertex can supply memory to the observed pair. [Exact preparations](check_records.py)

The optimal first-order sampler at $t=1/\sqrt2$ needs $r=3-2\sqrt2$ as one of its conditional probabilities. A conditional probability need not by itself be a native unconditional event. There is a stronger obstruction: every minimizing first-order law assigns probability $e^2/(1-e)=5/2-7\sqrt2/4$ to the joint event $U=V=1,M=0$ in the first order. Equality in the strictly monotone agreement bound forces the two error rates $r$ on each winning middle fiber. An automorphism sending $\sqrt2$ to $-\sqrt2$ takes this event probability above one. A finite flat root-of-unity circuit from a sharp start remains unitary after conjugating its gain numerators, and the conjugate of each coordinate-event probability is still in $[0,1]$. Thus the exact optimal *recorded* law cannot be sampled by this finite circuit class. The same argument excludes the unrestricted optimum: the probability that all three visited tests win is then $1-3e$, whose conjugate is negative.

Finite full-vertex samplers can nevertheless approach the first-order minimum with **exact** edge marginals. Append $n-1$ independent native Bernoulli($e$) bits to the current error bit. On each Hamming sphere permute the strings so the old and new first-bit-one sets have the smallest possible intersection. This preserves the exact Bernoulli law. For a sphere of weight $h$, the intersection fraction is $(2h/n-1)_+$. Its expectation tends to zero because $e<1/2$. With fresh ancillary bits at each update the resulting kernels approach the optimal one. At $n=16$ their order distance is 0.464528. These samplers can inspect both bits of the current vertex. They are alternative history generators, not local instruments that read the original entangled pair without disturbance. [Exact finite-sampler check](check_order.py)

**Review scope.** The mathematical challenges and independent replays were same-family computations. Lean checks the parity identity and the agreement and scalar inequalities under their stated premises. The mapping to conditional independence, the attaining construction, and the experimental interpretation are specified above; no laboratory trajectory check is claimed.
