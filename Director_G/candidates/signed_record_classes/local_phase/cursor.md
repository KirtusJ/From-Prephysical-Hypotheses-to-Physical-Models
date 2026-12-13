# When is a shared orientation a local record?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Fixed chain](chain.md) · [Memory cost](cost.md) · [Lean lemmas](Cursor.lean) · [PCP-OS](cursor.c) · [Replay](cursor_check.py)

The earlier chain can align every link. A distant reader holding only one real plane still cannot read an orientation. Here two planes at a station hold a **relative** bit. A time-independent interaction writes the bit to successive stations, then can undo the writing. We ask for the probability that **all** stations answer correctly on a fresh run, including any correct guesses at unwritten stations. No clock observation or acceptance filter is used.

At 26 stations, a designed interval gives at least 99.998% correct groups. A uniformly timed read over the same device's whole cycle gives only 51.82%. We also give a longer, uniformly coupled construction with at least 99% complete delivery at a random time in any window of the specified length.

## What the setup supplies

- The source at site 0 has a binary label $s=\pm1$ with equal priors. Its two real planes $A,B$ have state $\rho_s=(I+sQ)/4$ with $Q=-J_AJ_B$, $J|0\rangle=|1\rangle$ and $J|1\rangle=-|0\rangle$. The two rank-two supports are orthogonal. The label, preparation and probability rule are given.
- Each receiving site $1,\ldots,k$ has two independent planes initialized in $|00\rangle$. Readers can jointly measure $Q$ on their own pair. They need neither a neighboring plane nor the source to do this. Each trial makes one read at the selected time. We do not assume that repeated interventions leave later readings unchanged.
- A cursor with positions $0,\ldots,m$ starts localized at zero, $m\ge k$. Its one-excitation sector, location, path, couplings and time unit are stipulated. This is the circuit propagation idea in [Caha, Landau and Nagaj, section II](https://arxiv.org/pdf/1712.07395#page=4) with real skew generators and an explicit read criterion. The broader question of when records support independent local access motivates [work on spectrum broadcasting](https://arxiv.org/abs/1305.3247). We test a specified measurement here.

The blanks supply $2k$ initialized binary registers. In a given one-excitation space, localization adds $\log_2(m+1)$ bits of purity relative to its maximally mixed state. If the apparatus instead starts as $m+1$ unconstrained two-state cells, a definite single-excitation string is pure in that entire space. Charging only the logarithm would hide the cost of supplying the sector. These are resource counts for the construction, with no claim of minimality.

## A local write and its inverse

On one rail define $q_j=-J_{j-1}J_j$, $Z=\operatorname{diag}(1,-1)$ and

$$
W_j=(I+q_j Z_j)/\sqrt2=(I-J_{j-1}X_j)/\sqrt2 ,
$$

where $X$ swaps coordinates. Since $q_j$ and $Z_j$ anticommute and square to one, $W_j$ is real orthogonal, commutes with $J_{j-1}$, and sends $Z_j$ to $q_j$ under conjugation. Use $V_j=W_j^A W_j^B$ on the two rails. For $j>k$ use identity. The two new same-rail comparisons are positive after the write. Their product times the old station comparison is exactly the new station comparison. Every previously written comparison survives the next write.

Equivalently, in the complexified calculation put $|a\rangle_J=(|0\rangle-\mathrm i a|1\rangle)/\sqrt2$. Given the two source signs $a,sa$, the next site goes from $|00\rangle$ to $|a\rangle_J|sa\rangle_J$. The real state is the equal mixture over conjugate choices of $a$. A single rail alone has the same statistics for either label, even if collected over many sites. A joint measurement confined to one station recovers $s$ after writing.

These signs are a calculation in a diagonal basis. No station has to prepare or observe an isolated complex eigenvector. In particular the construction distributes an orthogonal label, with no cloning of an arbitrary input.

## A continuous local dynamics

Write $F_0=I$ and $F_j=V_j\cdots V_1$. The generator is

$$
G=\sum_{j=1}^m c_j\left(|j\rangle\langle j-1|\otimes V_j
-|j-1\rangle\langle j|\otimes V_j^{\mathsf T}\right).
$$

Each term is supported on an adjacent pair of cursor cells and their local stations. A hop can be implemented in the one-excitation sector by exchanging $10$ and $01$ and applying the data map in the appropriate direction. Each edge generator has norm $c_j\le1$. This assumes joint operations on the indicated factors, without an elementary two-body compilation.

Conjugating by the block diagonal orthogonal $D=\sum_j |j\rangle\langle j|\otimes F_j$ gives $D^{\mathsf T}GD=C\otimes I$, where $C$ contains just the directed skew hops. Thus if $p_j=|(e^{tC})_{j0}|^2$, ignoring the cursor gives the data mixture $\sum_j p_j F_j\rho F_j^{\mathsf T}$ for the stated start. Different cursor positions do not interfere in this read. They can interfere during a subsequent return.

At position $j$, sites through $\min(j,k)$ give $s$ with certainty and all remaining blank pairs give independent fair signs. With $D_i=\sum_{j\ge i}p_j$,

$$
P_i=\frac{1+D_i}{2},\qquad
P_{\rm all}=\sum_{j=0}^m p_j 2^{-\max(k-j,0)},\qquad
D_k\le P_{\rm all}.
$$

$D_k$ is the probability of complete writing under the history decomposition. $P_k$ tests just the last station. The latter exceeds $P_{\rm all}$ whenever there is a positive chance of two or more blanks. The probabilities are equal at both specified source settings, so the prior does not affect them.

## An engineered interval versus an unannounced read

Take $m=2k$, $c_j=\omega\sqrt{j(m+1-j)}$ and $\omega=2/(m+1)$. With $\theta=\omega t$, the symmetric-power rotation in the [mirror calculation](chain.md) gives a binomial position $J_c$ with $m$ trials and parameter $\sin^2\theta$. For $\pi/3\le\theta\le2\pi/3$, the smallest delivery probability occurs at either boundary. This follows by coupling the trials with the same uniform variates at every parameter. At $\theta=\pi/2$ all sites are written. At $\theta=\pi$ all are blank again.

A read uniformly distributed over $0\le\theta\le\pi$ instead uses the arcsine mixture
$$
\bar p_j=\binom{2j}{j}\binom{2m-2j}{m-j}4^{-m}.
$$
Integrate the binomial probabilities with $u=\sin^2\theta$, so the density is $1/(\pi\sqrt{u(1-u)})$. The beta integral yields the displayed weights. Symmetry gives $\overline D_k=(1+\bar p_k)/2\to1/2$. The contribution from correct guesses also tends to zero. For each fixed distance from $k$ the point mass vanishes and the remaining weights are bounded by a geometric tail.

| Stations | Window minimum delivery | Window minimum all correct | Whole-cycle delivery | Whole-cycle all correct |
|---:|---:|---:|---:|---:|
| 3 | 0.962402 | 0.980011 | 0.548828 | 0.659058 |
| 8 | 0.992530 | 0.995816 | 0.519283 | 0.560074 |
| 26 | 0.999972 | 0.999984 | 0.506063 | 0.518243 |
| 64 | 0.99999999966 | 0.99999999980 | 0.502477 | 0.507435 |

The interval occupies a third of the cycle. These are instantaneous success probabilities at each allowed time, with a fixed start. They do not establish the existence of a particular undisturbed history.

## A uniform path and a finite time guarantee

Take $c_j=1$ on all edges, including the idle region. Put $N=m+2$. Multiplying the coordinate basis by successive powers of $\mathrm i$ turns the skew path into the ordinary path evolution up to a common choice of time direction. Its frequencies are $\lambda_r=2\cos(r\pi/N)$ and its real eigenvectors have entries $\sqrt{2/N}\sin((j+1)r\pi/N)$ for $r=1,\ldots,N-1$.

The distinct frequencies give infinite-time mean position weights $(1+\tfrac12{\bf1}_{j=0}+\tfrac12{\bf1}_{j=m})/N$. This follows by expanding the product of the two squared sines at the start and at $j$. The extra constant terms occur only when $j+1=1$ or $N-1$. Therefore

$$
1-\overline D_k=(k+1/2)/N,\qquad
1-\overline P_{\rm all}=(k-1/2+2^{-k-1})/N.
$$

**Finite windows.** Let $L$ be either diagonal failure effect, with entries supported at $j<k$ in $[0,1]$. In the frequency basis $\|L\|_F\le\sqrt{k}$. Average over any interval of length $H$ with a start independent of the read. Each off-diagonal frequency contributes a factor at most $2/(H|\lambda_r-\lambda_s|)$. For $\theta_r=r\pi/N$,

$$
|\lambda_r-\lambda_s|
=4\sin((\theta_r+\theta_s)/2)\sin(|\theta_r-\theta_s|/2)
\ge \frac{4|r-s|}{N}\sqrt{\sin\theta_r\sin\theta_s}.
$$

Use concavity of sine and the chord bound on the half-difference. Multiplying by the two initial amplitudes $\sqrt{2/N}\sin\theta_r$ and $\sqrt{2/N}\sin\theta_s$ shows that the difference from the infinite-time mean is at most

$$
\frac1H\sum_{r\ne s}\frac{|L_{rs}|}{|r-s|}
\le\frac{2\sqrt{(m+1)k}}{H}.
$$

The last step uses Cauchy–Schwarz and $\sum_{s\ne r}|r-s|^{-2}<4$. The bound is independent of the starting phase of the window.

Two sufficient designs for every integer $k\ge1$ follow. They have deliberately different success criteria.

| Coupled steps $m$ | Read window length $H$ | Guarantee for one uniformly timed read |
|---:|---:|---|
| $200k$ | $6000k$ | All answers correct with probability greater than 99%, including chance successes |
| $300k$ | $7200k$ | All stations reached with probability greater than 99%, before counting chance successes |

For the first design the mean loss is at most $k/(200k+2)$ and the finite correction at most $2\sqrt{201}/6000$. For the second, $(k+1/2)/(300k+2)$ and $2\sqrt{301}/7200$ suffice. In each case the sum is below $0.01$. A given time can still be very bad. Both designs spend path length and assume an independently sampled observation time. The bounds certify sufficient resources, without optimizing them.

## Checking a continuous example from the independent review

Neon evaluated a uniform path with $k=5$, $m=55$ at 151 points on $[15,45]$. Its minimum last-station accuracy over those samples was 0.998342 to six decimals. The true minimum is **lower**. The following intervals enclose the continuous minima, with outward rounding.

| Quantity | Lower | Upper |
|---|---:|---:|
| Completion | 0.996620 | 0.996682 |
| Last station correct | 0.998310 | 0.998341 |
| All correct | 0.997903 | 0.997965 |

The replay evolves the 56 cursor amplitudes on a mesh of $1/128$ starting at zero. Its eighth-order Taylor recurrence rounds each component down in units of $10^{-16}$. At each step the computed input norm is checked against 2. Since $\|C\|\le2$, the discarded tail has norm at most $4/(64^9\,9!)$. The eight rounded terms give an additional error at most $64(64/63)10^{-16}$ per step by geometric summation. Exact evolution is orthogonal, so summing the bounds over 5,760 steps suffices. The error of a quadratic failure effect is at most three times the state error, below $10^{-9}$.

For any effect $0\le L\le I$, center it at $I/2$ in the double commutator. The magnitude of the second derivative is at most $4\|C\|^2/2\le8$. For last-site correctness this bound halves because its variable part is half the completion probability. Linear interpolation on each mesh interval therefore loses at most $1/128^2$, or half this for the last site. This check concerns one finite interval. It supplies no general scaling claim for untested uniform paths.

## What could mimic this?

A purely classical model chooses a cursor position from the indicated law and copies $s$ to the reached stations. Each unreached site supplies an independent random sign. That reproduces every joint comparison reported above. For the engineered path it can even use a single list of $m$ independent uniform numbers per run and count how many lie below $\sin^2\theta$ at each time. This last model is explicitly time driven and does not establish a rate-matched classical autonomous mechanism.

Neon's reflected ballistic control also makes accurate records without a stochastic time evolution. Its discrete cursor positions $0,1,\ldots,55,54,\ldots,1$ give 110 equally weighted ticks. Nine precede completion or follow uncomputation, so the fifth station's average accuracy is $211/220$. The value $107/112$ applies instead to the uniform stationary position law of a symmetric continuous-time Markov walk on 56 positions. Finite reversible evolution can recur. This does not by itself require this particular padding design.

There is a stronger local limitation. Conditional on position and label, the completed sites share the *same* hidden conjugate choice. For a real local effect the two conjugates give identical probabilities. Thus even a product of general local real measurements has the same distribution as on independent copies of $\rho_s$ at the completed sites. This extends to classical communication by conditioning on a fixed transcript. If two completed sites bring one rail each together and measure the comparison of those rails, the correlated preparation always agrees while independent copies agree half the time. Treating the completed stations as a product of independent records would miss that information.

[An intervening measurement](echo.md) alters a subsequent return. The result depends on the update even when its effects and its repeatability have both been calibrated.

## Checks and interpretation

[Cursor.lean](Cursor.lean) checks the local relay algebra, the lower bound for unconditional success given the position mixture, and the two finite design inequalities after the spectral estimate. The conjugation by the history map, the trigonometric and spectral bounds, and the local-access comparison are analytic.

The [PCP-OS guest](cursor.c) propagates the complete real amplitudes in the one-excitation sector using signed fixed point with 27 fractional bits and 12 Taylor terms per step. It uses four substeps per sampled time increment of $\pi/12$, reporting every second increment. It covers $k=1,2,3$ with $m=2k$, both clocks and the two orthonormal pure components of each source sign. The largest state has 1,792 real coordinates. The [independent replay](cursor_check.py) uses only the scalar path spectrum and binomial and combinatorial laws. It compares norm, arrival, source, first, last and whole-group correctness on 168 rows. The largest absolute discrepancy was below 0.829 parts per million. The 3 ppm check threshold allows rounding at the guest output and lies well below the smallest gap used to distinguish arrival and success in the three-station window example. Four corrupted inputs are rejected. The large-$k$ bounds are calculations, outside the guest simulation.

Run `python -IBO cursor_check.py` with the optional serial log or the output from a host C build using `-DHOST`. The reported window values use exact rational arithmetic before display rounding. The independent review by Neon was given the two rails, label state, blanks, clock class and objective. It recovered the same local transfer and the uniform-path limiting probability for a single station. The last-station comparison in that calculation should be compared with $P_k$, rather than $P_{\rm all}$.

The internal cursor supplies a reversible mechanism for making an existing distinction locally available. It uses initialized memory, a prepared label sector, an interaction rule, a time law and Born probabilities. The analysis does not derive a definite outcome, a time distribution or an enduring record from fewer primitives.
