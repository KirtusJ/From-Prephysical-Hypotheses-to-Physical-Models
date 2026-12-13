# What does it cost to prepare a shared orientation?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Local feedback](README.md) · [Separated readers](readers.md) · [Circuit outputs](circuit.md) · [Lean](Capacity.lean) · [PCP-OS](cost.c) · [Replay](cost_check.py)

A controller that records disagreements and corrects them needs somewhere to put the old disagreements. Starting with independent maximally mixed planes, perfect alignment of $k$ readers to a hub requires exactly $k$ clean binary registers in the reversible model below. Even an arbitrarily large, maximally mixed environment cannot replace one of them. But if the incoming planes contain order invisible to all the earlier circuit tests, the cost can fall to zero.

## What counts as a resource

Give a hub and $k$ readers one real plane each. On each plane $J|0\rangle=|1\rangle$ and $J|1\rangle=-|0\rangle$. Write $Q_i=-J_0J_i$ for comparison with the hub. The $Q_i$ are commuting symmetric involutions. The joint projector $P_g$ has $Q_i=(-1)^{g_i}$ for the $k$ bits of $g$. Its real rank is two. Success means $P_0$, including both conjugate orientations. The Born probability of this projector is stipulated.

Allow a joint real orthogonal transformation commuting with $J_0$, a pure register of dimension $L$, and any independent maximally mixed spectator of dimension $D$. The registers start independent of the planes and each other. They can be discarded at the end. Random choice of transformation independent of the input is allowed. No input-dependent external record, conditioning on success or fresh resets are available for free. The success probability describes the output before any verification apparatus is attached.

Commuting with $J_0$ preserves the hub orientation in the complexified description. It does not promise to preserve arbitrary data stored on the hub. Joint access is a strong assumption. We do not bound depth, geometry, control precision or energy here.

## Exact preparation law

For any real density matrix $\rho$ on the planes, form

$$
\bar\rho=\tfrac12(\rho+J_0\rho J_0^{\mathsf T}).
$$

Its real eigenvalues occur in pairs. Write each pair as $(p_j/2,p_j/2)$ and sort $p_1\ge\cdots\ge p_{2^k}$. Then

$$
\boxed{\displaystyle \max \Pr(\text{aligned})=\sum_{j=1}^{\min(L,2^k)}p_j.}
$$

**Upper bound.** The target and the allowed operation commute with $J_0$, so the average defining $\bar\rho$ leaves the answer unchanged. Each eigenspace of $\bar\rho$ is closed under $J_0$. Pick a real unit vector $v$, pair it with the orthogonal $J_0v$ and continue on their orthogonal complement. With the spectator, each pair gives a rank-$2D$ input projector $E_j$ including the fixed pure register. The pulled-back success projector $F$ has rank $2LD$. Set $q_j=\operatorname{tr}(FE_j)/(2D)$. These numbers lie in $[0,1]$, and their sum is at most $L$ because the $E_j$ have mutually orthogonal ranges. Thus $\sum_j p_jq_j$ is bounded by the displayed sum. Moving weight from a less probable pair to a more probable pair proves the inequality, including ties. Mixing protocols cannot raise the bound.

**Attainment.** Map the highest-weight pairs with the clean register to distinct $J_0$ pairs in the target times the register, taking $v,J_0v$ to $w,J_0w$. Complete the two paired bases to an orthogonal transformation. The spectator can be left alone. This step uses knowledge of the input density. It makes no measurement of which eigenvector arrived. The argument is an instance of the spectral ordering used in the [resource theory of purity, section IV](https://arxiv.org/pdf/1612.07570#page=3), with the extra commutation requirement handled explicitly here.

For a pure hub and independent maximally mixed leaves the average $\bar\rho$ is fully mixed. Dropping the hub condition lets one swap its purity into a leaf. For one leaf, the contact below then gives perfect alignment with no fresh register, whereas preserving $J_0$ limits the probability to $1/2$.

## A circuit for classical error patterns

Suppose $\rho=\sum_g \pi_g P_g/2$. The paired weights are exactly the probabilities $\pi_g$. Put $Z_i=\operatorname{diag}(1,-1)$ on leaf $i$ and define the two-plane contact

$$
T_i=(Z_i+Q_i)/\sqrt2.
$$

Anticommutation gives $T_i^2=I$ and $T_iQ_iT_i=Z_i$. Different $T_i$ commute with one another and with $J_0$. Their product decodes the state to $I_0/2$ times a classical distribution on the leaves. Reorder the leaf strings by decreasing probability, numbering from zero. For $0<r<\min(L,2^k)$ exchange the joint labels $(r,0)$ and $(0,r)$ of leaves and register. Encode again with the contacts. This permutation puts exactly the winning strings into the aligned sector, with the old information in the register. No observation or selective loss is needed.

With $L=2^b$ and $\pi$ uniform, the answer is $\min(1,2^{b-k})$. Equivalently, swap $b\le k$ blank bits into $b$ leaves and apply the contacts. With no clean input, the joint identity state remains exactly unchanged. For $k$ unanchored planes and unanimity alone the exponent is $k-1$, by naming one of those planes as hub.

**Return condition.** For initially maximally mixed planes, even a finite auxiliary in an arbitrary state cannot help if its whole marginal must be restored exactly. The total entropy cannot decrease under an independent mixture of reversible transformations. Subadditivity bounds the final total entropy by the sum of marginal entropies. The auxiliary contributes its original entropy and every other subsystem started at its maximum. The joint plane marginal must therefore remain maximally mixed. Initial independence and return of the whole auxiliary matter. Restoring only individual cells can consume correlations. This is a purity budget, with no temperature or work conversion assumed.

## The same circuit data can hide different costs

All three states below have uniform entrance weights $\operatorname{tr}(P_g\rho)=2^{-k}$. They give identical transcripts for **every** circuit in the [previous menu](circuit.md). The contacts $T_i$ change the menu by mixing orientation sectors.

| Input | Best alignment with no clean register | Clean bits for certainty |
|---|---:|---:|
| Joint identity divided by dimension | $2^{-k}$ | $k$ |
| Mixed hub and each leaf in the real state $\lvert0\rangle$ | $1$ | $0$ |
| Hidden correlation below, $k\ge2$ | $2^{1-k}$ | $k-1$ |

For the second row apply all $T_i$ to turn the definite leaf coordinates into definite positive comparisons. The third row removes even the possibility of finding a local purity difference. Put

$$
X=Q_1 Z_2\cdots Z_k,\qquad \rho_X=(I+X)/2^{k+1}.
$$

$X$ is a traceless symmetric involution with a traceless factor at **every** site. Every proper marginal is maximally mixed. $X$ anticommutes with $Q_2$, so each diagonal block $P_g X P_g$ vanishes. Yet applying $T_2,\ldots,T_k$ turns $X$ into $\prod_i Q_i$, leaving only even error patterns. This recovers exactly one bit of order. The word “hidden” refers to an operation restriction. The construction supplies no independent physical source of that order.

## Noisy preparation and finite compression

At independent error probability $1/20$ each string of weight $j$ has probability $19^{k-j}/20^k$. Sort by increasing $j$, keep the lightest strings until their cumulative probability reaches $0.99$, and allow a partially filled final weight class. This is the fixed-length almost-lossless coding problem on the error strings. See [Kostina and Verdú, Remark 3](https://arxiv.org/pdf/1102.3944#page=6) for that coding convention. Here a codeword is the register state left over from a reversible transformation.

| Readers | Last error count used | Minimum clean bits at 99% |
|---:|---:|---:|
| 26 | 4 | 15 |
| 1,000 | 67 | 349 |
| 1,000,000 | 50,508 | 288,540 |

At 26 readers the minimum number of strings is 17,166. Replace the independent law by either of the two [exchangeable controls](readers.md), choosing positions uniformly given the number of errors. The distribution on counts $1,5,6$ with masses $(149,7,4)/160$ needs 203,944 strings and **18** bits. The distribution on $0,2,3$ with masses $(97,117,26)/240$ needs 2,686 strings and **12** bits. Both have exactly the same one- and two-reader error laws as independence. In each case the controller knows the preparation law.

For any fixed success target strictly between zero and one, independent errors of fixed probability $0<e<1$ require $b/k\to h_2(e)$, where $h_2(e)=-e\log_2 e-(1-e)\log_2(1-e)$. Indeed $-k^{-1}\log_2\pi_g$ converges in probability to this number by the law of large numbers for the error count. For any $\delta>0$, all but vanishing mass lies on at most $2^{k(h_2+\delta)}$ strings of probability at most $2^{-k(h_2-\delta)}$ each. Any $2^{k(h_2-2\delta)}$ strings then have vanishing total mass. At $e=0.05$ the limiting cost is about 0.2864 bits per reader.

The [18-bit public message](message.md) for a million readers assumed 19 already-prepared independent launches, local processing and a retained reference, with no subsequent joint operation. The 288,540 bits here initialize a reversible processor for **one** noisy launch with joint access. Neither number pays the other's bill. In particular the earlier feedback preparation assumed writable records. The distinction matters when proposing a closed dynamics that might supply them.

[A chain that spends this budget](chain.md) aligns the leaves at a specific time with a fixed generator, then loses the alignment.

## Checks and limits

[Capacity.lean](Capacity.lean) checks the weighted maximum inequality, cancellation of the common rank and the counting bound on reversible label assignments. The real spectral pairing, contact construction, entropy argument and asymptotics are analytic. No numerical table is being used to prove those steps.

The [integer guest](cost.c) propagates full real density numerators for one through five leaves, reads entrance and transformed weights, and checks each ranked register permutation including the unoccupied input labels. A measured PCP-OS x86-64 run with bounds and undefined-behavior traps matched all 57 rows from the [independent counting replay](cost_check.py). The guest can also be built with a host C compiler using `-DHOST`. Pass the output file as the optional argument to `python -IBO cost_check.py`. Five altered payloads must fail. The million-reader result uses directed arithmetic at 46 and 75 decimal digits enclosing both cumulative probability and fractional code size between adjacent powers of two. The two smaller independent cases also use exact rationals. No million-body state was allocated.

This establishes which resources work under the stated transformations. It leaves the supply of initial order, the allowed physical contacts, the probability rule and the occurrence of a particular outcome open.
