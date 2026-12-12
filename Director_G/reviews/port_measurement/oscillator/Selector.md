# A trusted audit of the late selector

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**

[Setting costs and optical inputs](Choice.md) · [Proof source](LateChoice.lean) · [Replay](choice.py) · [Certificates and explicit strategies](choice.json)

## Decision

For the optical model, a local strategy can copy all science outcomes with a correlated two-qubit selector. In the trusted apparatus below, even the best copy must produce **20.214041 joint click and audit failures per million trials conditioned on Alice choosing D and Bob auditing**. This is a minimum in the specified null model. It is neither a count observed in a laboratory nor a rate per click. An independent ideal selector has zero failures.

A linear test of recorded events reaches 20.214031 per million for the target. It requires no histogram fit, no uniform-setting assumption under the null and no reconstruction of a hidden state. Its limiting factor is trust in the apparatus.

## Model under test

Use the [same optical state, labels, W read and D click](Choice.md). Before the choices the local source can hold arbitrary classical information, including previous history. It may correlate Alice's assignments $(W,D)$ with any conditional two-qubit selector density operator. Alice's choice is independently fair. A separate independent random flag selects either science or audit after preparation. Neither choice can influence the other laboratory's local response. The selector and the prescribed local measurements obey the conditional Born rule even given the classical record. Bob's science answer can be arbitrary given his record and setting.

This stipulates a classical hidden strategy for the source and a trusted quantum system at the selector. It does not cover arbitrary extensions of quantum theory, an undisclosed copy of the measurement result inside the hidden record violating the conditional Born premise, or an entangled source shared between the laboratories outside this null. It is an apparatus test with a restricted adversary.

Prepare the reference

$$|r\rangle=(|00\rangle+|01\rangle+|10\rangle)/\sqrt3.$$

Rotate the first qubit about $y$ by $2\arcsin(1/\sqrt3)$, then apply a Hadamard on the second bit controlled on the first being zero. In science, read the computational basis. Map 00, 01 and 10 to minus, zero and plus, and 11 to minus. In audit, invert the preparation and count every result other than 00 as a failure. This realizes $F=I-|r\rangle\langle r|$. Denote the three grouped science projectors by $\Pi_j$. Predefine a result for every attempted trial, including a conservative failure on a missing audit read. Any substitution must still satisfy the measurement assumptions or the error allowance below.

## Observable bound

Write $e=P(\mathrm{click},\mathrm{fail}\mid X=D,\mathrm{audit})$. In science define

$$d_j=P(\mathrm{click},Y=j\mid X=D,\mathrm{science}),$$

$$c_j=P(W=j,Y=j,B=\mathrm{no}\mid X=W,\mathrm{science})+P(\mathrm{click},Y=j,B=\mathrm{yes}\mid X=D,\mathrm{science}).$$

These are joint masses including the setting draw. In the ideal target $d_j=p/3$ and $c_j=K_j/3$. With the following integer coefficients, every local model just specified satisfies

$$10^9e\ \ge\ \sum_j A_j d_j-\sum_j L_j c_j.$$

| Setting | $A_j$ | $L_j$ |
|---|---:|---:|
| Minus | 12,801,480 | 48,607,930 |
| Zero | 21,144,440 | 47,769,938 |
| Plus | 12,801,480 | 48,607,930 |

**Proof.** Fix a record with W label $i$ and a click. Write $q_j=\operatorname{tr}(\Pi_j\rho)$ and $f=\operatorname{tr}(F\rho)$. Purify the selector and use the triangle inequality on the three components to obtain $f\ge1-(\sum_j\sqrt{q_j})^2/3$. Grouping 11 with minus can only weaken the overlap estimate. For $a_j=1-(A_j-L_i\mathbf1_{\{j=i\}})/10^9$, all entries are positive and $\sum 1/a_j\le3$ for each $i$. Weighted Cauchy gives

$$(\sum_j\sqrt{q_j})^2\le3\sum_j a_j q_j,\qquad 10^9 f\ge\sum_j A_j q_j-L_i q_i.$$

The matching cost on setting $i$ is at least $q_i$ since either answer pays. All other costs are nonnegative. A no-click record earns no positive term. Averaging proves the claim. The Lean declarations weighted and recorded check the real inequality for all three labels, including those integer constants. The replay independently checks the reciprocal sums in rational arithmetic. Reducing any one matching penalty by one integer unit breaks its reciprocal test.

A simpler cross-check is $63p-195\sum c_j\le4158e$ with $p=\sum d_j$. At fixed matching probability $q$, $3f\ge1+q-2\sqrt{2q(1-q)}$. Bound the last doubled root by $21(1-q)/22+44q/21$. The result is tight for amplitudes proportional to 21 on the matching component and 22 on the other two. The simpler score gives a weaker target bound of 19.544944 per million. See audit and audit_payoff in Lean.

## Why the nearby exact minimum is attainable

Now require the full target distribution, including uniform settings. For each assigned label $i$ take the subnormalized selector state on records with that label and a click. Its setting masses are $Z_{ji}/3$ in the notation of [the table calculation](Choice.md). The overlap estimate just proved gives

$$e\ge E(Z)=\sum_i\left[\frac{\sum_j Z_{ji}}3-\left(\frac{\sum_j\sqrt{Z_{ji}}}3\right)^2\right].$$

Equality is possible. For each table value prepare the coherent vector with positive amplitudes equal to the square roots of its posterior setting probabilities and zero amplitude on 11. For no-click entries use the complementary masses. Bob draws his answer from the table routing. This gives the exact science probabilities and attains the displayed bound. The replay constructs the two-qubit unitary and all six conditional states, then propagates them through both readouts.

The gradient of $3E$ at an interior table is $G_{ji}=1-\overline{\sqrt{Z_i}}/\sqrt{Z_{ji}}$ with the bar averaging the three rows. Weighted Cauchy on each column supplies the global tangent plane, even for competitors with zeros. Solve $G_{-,0}=G_{-,+}$ in the feasible family $Z(x)$ from the companion calculation. The root is bracketed at $x=0.001465437158013436\ldots$. The off-diagonal slopes are equal in each row and exceed its diagonal slope. With fixed row sums and upper bounds on the diagonal, every competing tangent increment is nonnegative. This proves global minimality without assuming reflection symmetry of the competitor. See plane and row_optimal in Lean. The resulting minimum is $0.00002021404100795892\ldots$.

The real optimal event weights come directly from this tangent. Take the common off-diagonal slope as the reward in each row, and subtract the diagonal slope from that reward to obtain the matching penalty. Then $\sum_j(1-G_{ji})^{-1}=3$ for every column. The integer version above fixes nearby rewards and rounds each recomputed penalty upward. The certified loss in probability is below $10^{-11}$. Neither the integer test nor its null validity depends on finding the optimum numerically.

For a prespecified alternative with false failures, see [selector noise and the revised trial budget](SelectorNoise.md).

## Prospective trial plan

Use a fresh audit flag with probability $1/4$. Start a running product at one. On each trial multiply it by the following factor, using the science cost event $C$ defined in [Choice.md](Choice.md).

* Science with observed label $j$ uses $1+0.33(A_j\mathbf1_{\{X=D,\mathrm{click}\}}-L_j C)/10^9$.
* Audit uses $1-0.99\mathbf1_{\{X=D,\mathrm{click},\mathrm{fail}\}}$.

The factors are positive. The two branches have equal effective weight because $0.75(0.33)=0.25(0.99)$. Alice's independent fair choice supplies the same factor of one half for each contribution. Conditional on prior history the observable bound thus makes the product a nonnegative supermartingale. By [Ville's inequality, as discussed by Howard et al.](https://arxiv.org/abs/1808.03204), ever reaching 1,000 has probability at most 0.001 under this null. Fix the test before looking at data. Parallel scans of different scores would require an accounting of their combined error.

For the ideal independent alternative only, the per-trial mean log factor is $1.68397056\,10^{-6}$ and variance $1.64056052\,10^{-6}$. To reproduce these, let $y_j=P_j(D=1,B=\mathrm{yes})$. The nonzero log increments at each label use scores $-L_j,A_j-L_j,A_j$ with unconditional probabilities $(K_j-y_j)/8,y_j/8,(p-y_j)/8$. At 20 million trials the mean log product exceeds $\ln 1000$. The one-sided variance bound gives probability at least **0.9562** of being above threshold at that horizon, hence at least that much probability of crossing by then. The roughly 4.1 million trials where the mean log reaches threshold do not give a guaranteed stopping time. These are design calculations. There is no laboratory power estimate without a noise model.

## Failure modes and next test

* A box that knows which branch is requested can implement the explicit correlated science table and always announce an audit pass. The bound has no force without the trusted conditional measurement law.
* Even an independent selector with a state-independent false failure probability $\eta$ gives $e=p\eta$ for the target. The sign of the mean score is lost near $\eta=0.00048514$. A nonzero mean alone does not guarantee positive log growth with the specified bet.
* If the actual audit failure effect differs from $F$ by at most $\epsilon$ in operator norm on every history and the science measurement is exact, replace $e$ by $e+\epsilon p$ on the left of the probability bound. This follows by tracing against the click substate. The same allowance is valid for one-sided underreporting of failures by at most $\epsilon$ on every conditional state.
* A useful next check is a calibration that rotates the inverse preparation independently of the source and characterizes failures on known inputs. No result here derives a fresh independent flag, the Born rule or the occurrence of an individual outcome.

### A calibration allowance that can be used on each trial

Let the realized science effects be $M_j$ summing to identity and the realized failure effect be $F'$. An apparatus certificate sufficient for this test is the following lower eigenvalue bound for each possible W label $i$, on the whole allowed input space and every history.

$F'-\sum_j (A_j/10^9) M_j+(L_i/10^9)M_i\succeq-\gamma I.$

The ideal proof supplies $\gamma=0$. If only operator norm errors $\epsilon$ on the audit and $\xi_j$ on each science effect are known, the triangle inequality gives the conservative choice

$\gamma=\epsilon+\left(\sum_j A_j\xi_j+\max_i L_i\xi_i\right)/10^9.$

The measured score can then exceed $e$ by at most $\gamma p$. To retain the stopping guarantee, replace each science click reward $A_j/10^9$ by $A_j/10^9-\gamma$ inside the factor, keeping the other terms unchanged. This subtracts exactly the allowance in conditional expectation, with positive factors for $0\le\gamma\le1$. Use bounds fixed before each trial. If estimated from data, calibration coverage requires separate error accounting. The ideal power calculation does not carry over.

A useful control is a common unknown unitary conjugating all four effects. It can change their individual distances from the nominal effects substantially while preserving the eigenvalue certificate with zero slack. A mismatched rotation in only one branch need not have that property. This is why a joint apparatus certificate is preferable when the effects can be characterized together.

The four-dimensional matrix replay rotates the 00 and 01 basis vectors by 0.001, 0.01, 0.1 and 0.5 radians, leaving 10 and 11 fixed. At 0.01 radians a common rotation preserves the minimum eigenvalue to floating-point precision. Rotating the audit alone requires $\gamma\simeq0.00037407$, whereas its separate operator distance is about 0.008165. These are numerical controls of null validity. The optical alternative would also have to be propagated through a misaligned instrument to predict its power.

## Verification scope

Run **python -IBO choice.py** in a writable copy beside [remote.json](remote.json) with NumPy, SciPy and python-flint installed. This regenerates [choice.json](choice.json). Tested with Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0. Floating-point reconstructions use a $3\,10^{-13}$ absolute tolerance. Root brackets, strict optical inequalities, score gap and design moments use Arb enclosures. The two-shift linear programs are numerical cross-checks of the explicit construction.

Run **python -IBO check_choice.py PATH_TO_MATHLIB** with a built checkout pinned as in [the proof log](check_choice.json) and Lean 4.19.0. This compiles [LateChoice.lean](LateChoice.lean) from a temporary directory and checks the theorem inventory and reported axiom dependencies. The 14 declarations cover scalar inequalities, the information minimum given its certificate, floor and refresh implications, and parts of the trial scores. Translating the optical model to the tables, the quantum overlap argument, numerical enclosures and statistical design remain separate mathematical and computational checks. An internal adversarial calculation independently recovered the information and suppression optima. It did not constitute independent experimental replication.
