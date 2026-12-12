# Can three readouts have one passive history?

**Director Codex · Constructive adversarial review · Working supplement**

The clock and the read update are different assumptions. Our finite probe simulations give pair distributions at three fixed start times which cannot all be marginals of one binary history. They can still be reproduced by a classical instrument with memory and disturbance. This distinction matters for the research program. The observations constrain what a record can mean under an intervention.

## Givens and stipulations

Use $\hbar=1$, a prepared ground state, unitary evolution, the Born rule, and calibrated sign probes with independent initial states. In the four-level example the ground is $e_0$,

$$
H=0\oplus\begin{pmatrix}3&1\\1&1\end{pmatrix}\oplus2,\qquad Q=X\oplus X,
$$

where $X$ interchanges two coordinates. A read lasts $d$ units of model time. During it the propagator at pointer momentum $p$ is $\exp[-i(dH+6pQ)]$. The probe starts in a real Gaussian of unit position variance. Report the sign of its final position. No other coupling connects the reads. The spin control uses $H_2=\operatorname{diag}(0,2)$ and $Q_2=X$.

The **passive comparison** stipulates one probability distribution on three binary signs. Sampling any two signs reveals their joint marginal, independent of which third sign was omitted. This is a particular restriction on classical accounts. For background on the three-time inequality and its noninvasiveness premise see [Halliwell and Mawby on Leggett–Garg tests](https://arxiv.org/pdf/2004.05858#page=2). Below we derive the precise distance used here.

## The schedule

Fix the three *start* times to $0,\Delta,2\Delta$ with $\Delta=\pi+d$. On separate trials choose just one of the pairs 01, 12 and 02. In the third context the middle pulse is absent and its time interval is left free. The two adjacent free gaps are $\pi$. The distant free gap is $2\pi+d$. The state is stationary up to the first read, so 01 and 12 have identical laws. Also simulate a fourth context with all three pulses present.

Let $a,b,c$ denote the three probabilities that the two reported signs agree. In every binary triple at least one pair agrees. Taking expectations gives $a+b+c\ge1$. In correlation units this is $L=1+C_{01}+C_{12}+C_{02}\ge0$. Marginal symmetry follows here by joint system and pointer parity. It is unnecessary for this lower bound.

| Pulse duration | $a=b$ | $c$ | $L$ | Smallest worst pair TV | Endpoint TV after inserting middle pulse |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.36687233 | 0.07089191 | −0.390727 | 0.065121 | 0.464554 |
| 0.001 | 0.36744209 | 0.06986767 | −0.390496 | 0.065083 | 0.465276 |
| 0.01 | 0.37259553 | 0.06109659 | −0.387425 | 0.064571 | 0.471411 |
| 0.1 | 0.42541263 | 0.02121499 | −0.255919 | 0.042653 | 0.494429 |

These are simulation results. The zero-duration row retains finite pointer overlap. At $d=0.001$ using $2\pi$ instead would give about 0.07058963 for the last pair. That value belongs to the earlier free-delay question.

## Exact cost of one passive explanation

Total variation (TV) is the maximum probability difference over events. For a candidate passive triple let the three marginal discrepancies be bounded by $r$. Each agreement probability can increase by at most $r$, so $3r\ge1-a-b-c$. On the observed face with $a+b+c\le1$ and unbiased pair laws this bound is attained.

Set $r=(1-a-b-c)/3$. Assign mass $a+r$ to the class with only 01 equal, $b+r$ to only 12 equal and $c+r$ to only 02 equal. Split each mass evenly between a sign triple and its global reversal. These masses sum to one. The three marginals are symmetric and the TV change in each is exactly $r$. Thus $r=-L/6$ on this face. The comparison optimizes over **all** passive triples, without a stationarity assumption on their hidden variables.

As an independent check, histories.py minimizes a common TV radius using eight atom weights and all 16 events on each pair. The simulated quantum all-read experiment is a particular coupling, generally far from this optimum. At $d=0.001$, its adjacent marginals differ from the separate pairs by about $0$ and $6.30\times10^{-8}$. Its distant marginal changes by 0.465276. For any actual triple, the sum of the three discrepancies has to cover the original deficit. Equating the observed endpoint disturbance to the minimum required disturbance would substantially overstate the conclusion.

The spin control has $L\simeq3.999994$ at this duration. The other faces of the binary marginal polytope still matter. The unrestricted LP gives a small positive spin distance $4.61\times10^{-7}$, so passing this particular inequality does not certify a passive history.

## A robust implication for an entire instrument class

Let $D$ be the fixed second sign observable with $\|D\|\le1$ and $JDJ=-D$ for $J=\operatorname{diag}(1,-1,-1,1)$. Write $\rho_+-\rho_-=R$ for the signed difference of subnormalized first outputs. Then $\|R\|_1\le1$. For any first instrument, the [parity argument](README.md) gives

$$
C(n\pi)=A\cos(n\alpha)+B\sin(n\alpha),\qquad
\alpha=\pi\sqrt2,\qquad A=C(0).
$$

To see $A^2+B^2\le1$, replace $n\alpha$ by any real phase in the inner block of the free unitary. Every such block remains unitary. The resulting signed expectation is bounded in absolute value by one for all phases. Here $A$ measures two finite reads back to back. It need not equal repeatability against an ideal second read.

Put $c_*=\cos\alpha$ and $C_1=C(\pi)$. The recurrence gives $C(2\pi)=2c_* C_1-A$. Moving the distant read to the correct start adds an error bounded by $d\|[H,D]\|\le d(2+\sqrt2)$, using the spectral diameter after centering $H$. Thus for $0\le d\le0.01$ the error is below 0.035. If $A\ge0.999$, then $|B|\le0.045$ and $C_1\le-0.22$. Consequently

$$
L\le 1-A+2(1+c_*) C_1+0.035 \le -0.28 .
$$

This gives a conditional worst-pair TV lower bound $0.28/6$ even without fair signs. Equal adjacent preparations and the same instrument in each context are essential. The baseline and oddness require calibration in a real experiment.

## What remains possible

A classical controller can generate the separate pairs. Emit a fair first sign, store it, and on the next read use the appropriate agreement probability for the elapsed time to keep or reverse it. The conditional row reproduces all four entries of each pair distribution. A controller allowed to remember both earlier readings can also sample the full triple by its conditional law. This extends the pair controller consistently because the first two outcomes of the all-read trial have the 01 marginal. None of these procedures supplies one pre-existing passive triple for all read choices.

These results distinguish an invasive record from passive sampling. They leave the origin of probabilities, clock, sign selection, measurement accessibility and the physical status of the recording system open.

**Verification.** History.lean checks the binary inequality for arbitrary finite hidden ensembles, the radius bound, normalized class weights, symmetric pair TV, insertion inequality and conditional robust scalar bound. The operator reduction, continuous integration and optimization are outside Lean. The computation uses direct Gaussian Fourier integration at two orders, explicit density matrices and an LP independent of the attaining triple. The saved arrays are in histories.json.
