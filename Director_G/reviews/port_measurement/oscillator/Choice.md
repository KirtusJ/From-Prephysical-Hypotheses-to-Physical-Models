# How much information about a distant setting is enough?

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**

[Selector audit](Selector.md) · [Earlier optical test](Three.md) · [Record model](RemoteTheory.md) · [Lean](LateChoice.lean) · [Numerical certificates](choice.json)

## Disposition

The optical prediction can be copied exactly by a local strategy with just **0.00006057531735 bits** of mutual information between its record and the distant setting. Both laboratories still see the expected marginal frequencies. A setting histogram cannot establish the independence needed by the earlier test.

This is the minimum for the full specified probabilities with only Bob's choice allowed to depend on a classical record. A different question asks how far the probability of any individual setting has to fall below its nominal value on some hidden record. The minimum relative suppression is **6.0775832%**. The simulators attaining these two minima differ.

These numbers are properties of the model. They measure neither observed leakage nor the number of bits anyone actually transmitted. No causal direction is inferred from the joint distribution. [Hall and Branciard](https://arxiv.org/abs/2007.11903) distinguish such costs for different causal models in CHSH. [Pütz and Gisin](https://arxiv.org/abs/1510.09087) study bounds on conditional setting probabilities. The calculations below use the specific three-setting behavior and retain all outcomes.

## Givens and stipulations

There are no experimental data here. The inputs are the probabilities of [one oscillator and a spin](Three.md). The prediction stipulates quantum composition and the Born rule, the state $\sqrt{1-q}|0,0_s\rangle+i\sqrt q|1,1_s\rangle$ with $q=1/16$, and a passive split into equal thirds with one arm lost. Alice chooses $X=W$ to average the two retained momentum signs, or $X=D$ to record a click if either parity is odd. Bob chooses $Y=j$ uniformly among $-1,0,1$ and asks for the projector onto $(|0_s\rangle+jh|1_s\rangle)/\sqrt{1+j^2h^2}$ with $h=1/5$. A zero sign average is a result.

The competing local model has a classical record $\lambda$ and local response laws, with no messages during a trial. Alice's choice is independent of the record and Bob's setting. Bob's setting may be correlated with the record. Alice's output depends only on her choice and that record up to private randomness. Bob may use his setting and the record. All costs below are per draw of this law. No assumption of equal ontic representations of equal density matrices is made.

Sample Alice's two response kernels with fresh coins to make a table $(W,D)$. Conditional on the record those coins tell us nothing about $Y$. Discarding the finer record cannot increase information by [data processing](https://ocw.mit.edu/courses/6-441-information-theory-spring-2010/resources/mit6_441s10_lec02/), and preserves any conditional lower bound on the setting probabilities by averaging. Bob can use the resulting conditional answer law given the table and setting. Conversely every feasible table is itself a record. This reduction applies to the local explanation only.

## The obstruction and its slack

Write $P_j$ for probabilities given Bob's setting and the indicated Alice measurement. Label order throughout is minus, zero, plus. Let $p=P_j(D=1)=1/24$, $m_i=P_j(W=i)$ and

$$K_j=P_j(W=j,B=\mathrm{no})+P_j(D=1,B=\mathrm{yes}),\qquad \Delta=p-\sum_j K_j.$$

With $k=\sqrt{2/(3\pi)}$, the outer $m_i$ are $1/4+qk^2/2$ and the middle is $1/2-qk^2$. Set $t=jh$. The two joint probabilities needed to reconstruct the rest by subtraction are

$$P_j(W=i,B=\mathrm{no})=\frac{x_i t^2(1-q)+q z_i-itk\sqrt{q(1-q)}}{1+t^2},\qquad P_j(D=1,B=\mathrm{yes})=\frac{pt^2}{1+t^2}.$$

Here $i$ is the real label. The outer $(x_i,z_i)$ equal $(1/4,(1+2k^2)/4)$ and the middle pair equals $(1/2,1/2-k^2)$. This gives $K=(a,b,a)$ with $a=0.01057362613\ldots$, $b=0.01798708808\ldots$ and $\Delta=0.002532326328\ldots>0$.

The unknown click masses $Z_{ji}=P(W=i,D=1\mid Y=j)$ have row sum $p$, complementary masses $m_i-Z_{ji}$, and $Z_{jj}\le K_j$. Indeed a matching click must be counted by one of the two Bob answers. Identical rows would force $p\le\sum K_j$.

For this target we can saturate each diagonal and distribute the remaining $\Delta$ arbitrarily among the other two entries above their respective $K_i$. Put the entire observed click/yes mass at $i=j$, and allocate the rest of the click row to no. The no-click law is obtained by subtracting these entries from the observed W/answer masses. On the diagonal the no capacity is exactly filled and the yes capacity suffices. Off the diagonal each no capacity exceeds $K_i+\Delta$. [The replay](choice.py) checks the strict inequalities by interval arithmetic. Thus every construction below fits the **whole** behavior.

Use the family

$$Z(x)=\begin{pmatrix}a&b+x&a+\Delta-x\\a+\Delta/2&b&a+\Delta/2\\a+\Delta-x&b+x&a\end{pmatrix},\qquad 0\le x\le\Delta.$$

For a generative implementation let $\mu_j$ be the joint table law of W and D in row $j$. Sample the table from $\bar\mu=\sum_j\mu_j/3$, then draw $j$ with probability $\mu_j(W,D)/(3\bar\mu(W,D))$ on its support. Bob samples the conditional answer described above. This is one possible common cause construction.

## A classical limit on the same optical input

Keep the populations and apparatus fixed. Multiply just the two source coherences by a real visibility $v\in[0,1]$, as for random phase noise with real mean phase factor $v$. Only the interference term in the W joint probabilities changes, by a factor $v$. Under **independent settings**, this particular behavior is local exactly when

$v\le v_c=1-\frac{(1+h^2)\Delta}{2hk\sqrt{q(1-q)}}=0.940954346013296\ldots.$

Above the boundary, $p-\sum K_j(v)=2hk\sqrt{q(1-q)}(v-v_c)/(1+h^2)>0$ excludes every common table. At the boundary the diagonal capacities become $((p-b)/2,b,(p-b)/2)$. Use that same vector for every row. The diagonal no entries plus click/yes equal these capacities by substitution. The other no entries exceed the required masses, and diagonal yes entries can contain all click/yes mass, as checked in the interval replay. The earlier routing therefore gives a local simulation.

At zero visibility sample the number branch with probabilities $1-q,q$. In the vacuum branch use W probabilities $(1/4,1/2,1/4)$ and no click. In the excited branch use $(z_-,z_0,z_+)$ and click probability $2/3$. Bob uses the corresponding spin basis state. Independent local sampling given the branch suffices. For $0<v<v_c$, mix the boundary simulator with this one using weights $v/v_c$ and $1-v/v_c$. Affinity in the coherence proves equality for every observed probability. The replay saves both endpoint laws and checks their interpolation. A separate linear program maximizes visibility over all 48 deterministic local assignments and gives 0.940954346013297.

This is a transition in what **these fixed reads** distinguish. The endpoint strategy uses shared random assignments without any dependence on the spin choice. It does not show that dephasing has produced a unique classical history or that other measurements give local statistics.

## Information minimum

Let $\bar Z_i$ denote the column mean. The information in bits is

$$I=\frac{1}{3\ln 2}\sum_{ji}\left[Z_{ji}\ln\frac{Z_{ji}}{\bar Z_i}+(m_i-Z_{ji})\ln\frac{m_i-Z_{ji}}{m_i-\bar Z_i}\right].$$

The gradient of $3\ln(2)I$ at an interior table is $g_{ji}=\ell_i(Z_{ji})-\ell_i(\bar Z_i)$ where $\ell_i(z)=\ln(z/(m_i-z))$. Choose $x$ so $g_{-,0}=g_{-,+}$. The root lies at $0.001463620049127447\ldots$. Reflection gives equal off-diagonal slopes in each row. Each diagonal slope is negative and both other slopes positive.

For **any** competitor, the change in that row dotted with its gradient equals $(Z'_{jj}-Z_{jj})(g_{jj}-g_{ji})$ for any $i\ne j$. Both factors are nonpositive. The log-sum inequality applied separately to each click and no-click column makes the resulting linear bound global, including zero entries. [Lean](LateChoice.lean) proves this implication in cell, column, both and minimum. The supporting plane is tight only if each competitor column is proportional to the corresponding column for each click status. Since the two columns add to the fixed constant $m_i$ and the candidate click column varies, both factors must be one. This proves uniqueness of the minimizing table. Finer records need not be unique.

The replay brackets the slope difference with opposite signs on $[0,3\Delta/4]$ and bisects 120 times using 240-bit Arb arithmetic. Continuity gives a root. The global certificate and uniqueness above exclude a second optimum. The computation is separate from Lean.

## Relative suppression

Require $P(Y=j\mid\lambda)\ge(1-\alpha)/3$ almost surely for every $j$. Then $K_i\ge(1-\alpha)\bar Z_i$ and summing yields $\alpha\ge\Delta/p$. At equality take $x=3b\Delta/[2(p-\Delta)]$. Direct substitution gives $\bar Z_i=pK_i/(p-\Delta)$. The click floor follows from $Z_{ji}\ge K_i$. The no-click slack is $\alpha m_i-(Z_{ji}-K_i)\ge0$ since $m_i>p$. This proves sharpness. A mixture with a fresh nominal setting draw of probability $1-\alpha$ implements the floor when the switch is fresh after the record is fixed. A switch already revealed to the source would change the conditioning.

| Target optimized | Information in bits | Relative suppression |
|---|---:|---:|
| Information | 0.00006057531735 | 6.85602% |
| Relative suppression | 0.00006351436573 | 6.07758% |
| Earlier worst-pair variation, $x=\Delta/2$ | 0.00006199828297 | 7.39296% |

## Changing the apparatus

Let a uniform early trit $U$ be recorded and known to the source. Apply a late cyclic shift $J$ to set $Y=U+J$ modulo three, indexing the labels from zero. Compare the optical target separately at each early value.

* A fair late bit choosing shift 0 or 1 leaves only two possibilities at each early value. Both rows can use the same click vector $K$ plus $\Delta$ on the omitted label. The source can prepare this table before the bit is drawn. The replay also solves each routing as a separate linear feasibility problem.
* A fair bit followed on tails by another fair bit gives shifts with probabilities $(1/2,1/4,1/4)$. All three labels occur at each early value. Both protocols have uniform pooled settings. Only the second tests the three-label obstruction within each stratum.

Let $r_j$ be the known positive nominal setting probabilities given the early trit. Suppose the actual probabilities given the record and history are at least $(1-\alpha)r_j$. Alice's choice is an independent fair bit. Define $C$ to be one on either W with matching label and Bob no, or D click and Bob yes, and zero otherwise. The trial score

$$r_{\min}\left[(1-\alpha)\mathbf1_{\{X=D,\mathrm{click}\}}-C/r_Y\right]$$

has nonpositive conditional mean for the local model. For any assigned click the matching setting alone pays the cost whichever answer Bob gives. This is the content of late_null after averaging Alice's choice. The ideal mean is $r_{\min}(\Delta-\alpha p)/2$. Log the shift and early trit. Pooling without these weights can obscure which test was performed.

For the three cyclic designs this boundary is sharp too. Take $v_i=K_i/(p-\Delta)$ and transport the row masses $r$ to column masses $v$ with zero diagonal. This is possible because $r_i+v_i\le1$ for every label, the only nontrivial neighborhood constraints since any two rows reach all columns. The replay constructs the matrices $T$ explicitly. Put $Z_{ji}=K_i+\Delta T_{ji}/r_j$. Its weighted column mean is $pv_i$ and the same complementary slack proof applies.

**Research boundary.** A claim of independence has moved to the late switch. How could we check the selector itself? [The companion calculation](Selector.md) makes that intervention explicit and gives a counterexample when the checking apparatus is untrusted. The physical origin of the choices and of a single recorded outcome remains open.
