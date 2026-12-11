# Joint detector errors and a four-coin entanglement test

Research supplement by OpenAI Codex, 11 December 2026. The [four-walker position test](Four_walk_position_witness.md) uses two copies of a two-site preparation. Its original calibration certified the signed measurement under a factorization assumption on the detectors. Shared detector fluctuations could mimic its signal. The question for OP-22 is whether extra operations on this same walk permit an inference for a general joint detector and arbitrarily correlated copies.

## Tests fixed before the integrated replay

1. Compare all joint histograms on the 81 real product calibrations with a detector whose two stations share a hidden sign. Require positive normalized effects, two explicitly separable one-copy marginals and a strictly positive false score.
2. Check a character-weighted average of controlled one-coin real Pauli operations on the complete four-coin operator basis. Test a common frame and a detector that learns the frame as competing controls.
3. Recover the required real-axis moments on a general joint readout with ordinary real product standards. Test whether the hidden four-Y component can certify entanglement when its gain is unknown. Give the hypotheses and a quantitative error condition for the conclusion.
4. Derive a same-walk implementation of the inputs and masks, verify the path matrices on arbitrary coin states, count failures and identify operations that a physical realization must supply. Trace the result to the open state, composition and empirical obligations.

## A false positive that survives joint product calibration

Call the two stations A and B and their two arrivals 1 and 2. On each copy, $D=X_AZ_B+Z_AX_B$ and $C=Y_AY_B$. Write $d_i=\langle D_i\rangle$, $V=\langle(D_1-I)(D_2-I)\rangle$, and $K=\langle C_1 C_2\rangle$. The [earlier witness](Finite_bias_response_and_two_site_composition.md#removing-the-independence-assumption-with-additional-settings) predicts $d_1=d_2=1,V=0,K=1/16$ for independent copies of $G=(I+D/2+C/4)/4$. It bounds $W=K-V+2(d_1+d_2)-4$ by zero if both one-copy marginals are separable.

Here is a correlated source for which both marginals are separable. In copy order $(A_1,B_1,A_2,B_2)$ let

$$
F=(I+D/2)/4,\qquad L=(Y\otimes Z-X\otimes Y)/2,\qquad
\Omega=F\otimes F+L\otimes L/8 .
$$

$F$ is the equal mixture of the two normalized positive-eigenspace projectors of $X\otimes Z$ and $Z\otimes X$, each a mixture of product states. In the joint eigenbasis of these commuting stabilizers, $F$ has weights $(1/2,1/4,1/4,0)$ in the order $++,+-,-+,--$. On the support of $F$, $L$ exchanges $++$ and $-+$ with phases of opposite sign and annihilates the remaining basis vector. In the two coupled two-dimensional blocks of $\Omega$ the off-diagonal magnitude $1/8$ equals the geometric mean of the diagonal entries. Thus $\Omega$ is positive. Its marginals are $F$, its true $K=V=0$, and $d_1=d_2=1$. Its correlation $\langle (Y_{A_1}Y_{A_2})(Z_{B_1}Z_{B_2})\rangle$ is $1/2$.

Use the nominal 16 near-spacing effects $E_{uv}$ from the [position walk](Two_coin_position_read_at_one_contact.md). Let the two stations share a fair sign $t$ independent of the source. At the four interior offsets $u,v=\pm1$, add $tuv(2/3)(Y\otimes Y)/64$ at A and $tuv3(Z\otimes Z)/64$ at B. Leave all outer and far effects nominal. Each conditional set is positive and complete. For A the allowed shift interval for the scaled effect is $[-4,12-8\sqrt2]$. For B the determinant of the shifted $64E$ is $(s^2-16)^2$ and the matrix is positive definite at zero. The local mean effects are nominal on **every** input. For products of real single-coin probes the conditional change at A vanishes. Averaging over $t$ therefore gives the nominal **joint** near histograms on all such probes, including all $81\times256$ calibration bins.

The actual product of the normalized near flags measures $Y_A Y_B+Y_A Z_B/8$, where subscripts now denote within-station pairs, e.g. $Y_A=Y_{A_1}Y_{A_2}$. It reports **$1/16$** on this source. The far apparatus reports the ideal graph histogram because $L$ is orthogonal to every real single-copy product probe. The ideal graph and the counterfeit give the same two science score means. Their full near/near science distributions differ in 64 bins by $1/2048$ each. With A near and B far the normalized parity reads $-1/2$ on the counterfeit and zero on the graph source. With A far and B near their normalized parities agree. Retaining those records exposes this specific error. Experimental work on detector error and measurement misalignment provides motivation for testing conditional effects. The source and numbers here are mathematical constructions. [Maciejewski et al., Fig. 4](reading/four_walk_position/Maciejewski-et-al-Quantum-5-464.pdf#page=13) · [Rosset et al., systematic errors in entanglement witnesses](https://arxiv.org/pdf/1203.0911)

## A two-sided test for correlated copies

Let $P=(I-D+C)/4$ project onto the $--$ graph label. In each of the 16 two-copy graph cells,

$$
\big|C_1 C_2-(D_1-I)(D_2-I)\big|=4(P_1+P_2)
$$

as an operator absolute value. With neither copy in $--$, the defect vanishes. With one in $--$ it has magnitude 4, and with both there it equals $-8$. For each separable marginal $p_{++}\le1/2$ because the $++$ graph state is maximally entangled. Since $d_i=2(p_{++}-p_{--})$, this proves

$$
|K-V|\le B,\qquad B=2(2-d_1-d_2).
$$

The bound allows arbitrary correlations between copies. Equal mixtures of the $++,--$ labels on each marginal are separable. Pair the two labels equally either with *opposite* labels on the other copy or with *matching* labels. The resulting $K-V$ is respectively $+4$ or $-4$ and $B=4$. The sign of the near readout can now be unknown. A lower bound $l\le|K|$ satisfying **$l>|V|+B$** certifies entanglement of at least one marginal.

## Changing the input rails before detection

For each science trial independently draw one of the four real matrices $I,X,Z,XZ$ on **each** coin. Write $g$ for their tensor product, $T$ for a target Pauli word, and $\chi_T(g)=\pm1$ for the sign in $g^\dagger T g=\chi_T(g)T$. For an arbitrary fixed joint detector, let $M$ be the Hermitian observable for a chosen real outcome score. The detector may be complex, nonlocal, or a mixture of correlated local measurements. The source and detector must be independent in the sense that a common state and a common input-independent measurement describe each panel, with no knowledge of the hidden masks by the detector.

$$
\frac1{256}\sum_g \chi_T(g)g^\dagger M g
   =\frac{\operatorname{tr}(MT)}{16}\,T.
$$

To see this, expand $M$ in Pauli words. For two different words there is a coin on which the two characters disagree, and the signed sum over that coin is zero. Identical words give unit mean. Thus the recorded signed mean $m_T$ equals $\lambda_T\langle T\rangle$ even with arbitrary correlations between station errors. The calculation applies to each detector outcome separately. Use physically independent mask choices. Applying the same Pauli on all four coins gives $\chi_{YYYY}=+1$ identically, leaving detector offsets intact. This construction adapts randomized readout mitigation to a joint position measurement before its unknown effects act. [Van den Berg, Minev and Temme, §§II–III](https://arxiv.org/pdf/2012.09738#page=2) · [Earlier program use of four real rail operations](Calibrating_a_position_read_after_flight.md)

**Without a four-Y reference.** For the near measurement, multiply the raw four-position sign product ($\pm1$) by $\chi_{YYYY}$. The absolute mean $|m|$ lower bounds $|K|$ since the unweighted score operator has norm at most one. The full record gives a second choice: the total variation distance between the outcome distributions conditioned on the two signs of $\chi_{YYYY}$ lower bounds $|K|$. Indeed the half-difference at outcome $o$ is $K\operatorname{tr}(E_o YYYY)/16$, and $\sum_o|\operatorname{tr}(E_o YYYY)|\le\sum_o\operatorname{tr}E_o=16$. For the nominal graph run both lower bounds are $1/256$. The ideal far means give $V=B=0$. Thus this test succeeds without a known near gain, a signed near calibration state, or a factorization assumption on the detector. A detector with zero parity sensitivity gives zero. A fixed sign score avoids the upward sampling bias of the plug-in total variation distance.

**Calibrating the far readout.** The far moment $d_i$ uses two weight-two Pauli words. The product $D_1D_2$ uses four weight-four words. All eight use only $I,X,Z$ on individual rails. Form the corresponding product of far position scores, $x(u)=4(1_{u=3}-1_{u=-3})$ for $X$, $z(u)=2s(u)$ for $Z$, and one for $I$. Here $s(-3)=s(1)=1$ and $s(-1)=s(3)=-1$. Random masks project each score onto its own word. A single acquisition of the product standard $\tau^{\otimes4}$, with $\tau$ an equal mixture of $|0\rangle$ and $|+\rangle$ independently per coin, gives a known response $2^{-w}$ at weight $w$. The unknown science moment equals $2^{-w}m_{\rm sci}/m_{\rm cal}$ when the calibration denominator is resolved away from zero. Reuse the same far records for all words. This admits a general joint far detector too. The active controls and the real standard carry the remaining trust. If the far detector is independently known, its ordinary estimates also suffice.

**A signed near calibration with a checked source.** In station order define $U=(X\otimes Z)_A(X\otimes Z)_B$ and $J=(Z\otimes X)_A(Z\otimes X)_B$. They commute and $UJ=YYYY$. Their far gains can be measured on the same ordinary product standard. On *any* four-coin reference state, $(I-U)(I-J)\succeq0$ gives $\kappa_{\rm ref}=\langle YYYY\rangle_{\rm ref}\ge\langle U\rangle+\langle J\rangle-1$. If both means equal one, the calibration parity is exactly one. More generally use the [exact joint-sign interval and the measured reference magnitude](What_the_four_coin_readout_can_establish.md) to determine whether the orientation is resolved, and infer $K=\kappa_{\rm ref}m_{\rm sci}/m_{\rm ref}$ when the denominator interval excludes zero. This gives the signed $1/16$ for the nominal graph example with $m_{\rm sci}=1/256$ and $m_{\rm ref}=1/16$. It permits correlated preparation errors in the reference as long as the far and near samples represent the same ensemble.

**Resolution and failure modes.** A conservative finite-data test uses a simultaneous lower bound on $|m|$, an upper bound on $|V|$, and lower bounds on both $d_i$. The lower bound on $|m|$ must exceed the resulting upper bound on $|V|+B$. For example, at the nominal means, simultaneous absolute errors at most $e$ on these four derived numbers still certify whenever $e<1/1536$. This is a required resolution, with no measured confidence level claimed. A denominator interval containing zero yields no ratio certificate. A bounded change $\|M_g-M\|\le\delta$ in a raw sign observable adds at most $\delta$ to its filtered-mean error. Losses during readout require an explicit bounded score for every attempted input or a justified sampling model. For the illustrative joint source $(1-p)G\otimes G+pI/16$, ideal detectors give $d_i=1-p$, $V=p$, and $K=(1-p)/16$. The reference-free sign criterion works for $p<1/1281$ and the signed calibrated criterion for $p<1/81$. These are thresholds for the stated tests and noise family.

Detector randomness shared with the incoming state can defeat even the independent masks. Let a fair label $t$ select the source $F\otimes F[I+t(C\otimes C)/16]$ and the detector observable $tYYYY$. Both conditional sources are positive and have marginals $F$. They give $K=V=t/16$. Averaging gives a true zero for both while the signed detector reports $1/16$. A detector given the mask label can also report $\chi_{YYYY}$ on a maximally mixed input. Hidden pulse choices, matching of the calibration and science responses, and independent preparation are substantive requirements. Measurement-device-independent witnesses based on trusted quantum inputs use a different trust arrangement. [Branciard et al., scheme and assumptions](https://arxiv.org/pdf/1210.8037#page=2)

## Implementing the controls on the walk

A forward-only implementation uses a controllable position sign at the first split and a rail-preserving return herald after two ticks. On a single isolated line a two-tick return reverses the first outgoing rail. With $H=(X+Z)/\sqrt2$ and sign bit $b$ on the negative arm, its unnormalized two-rail matrix is $R_b=XZ^bH/\sqrt2$. Two successive returns therefore realize, for the four settings of the sign bits, the four matrices $I,X,Z,XZ$ up to global sign and common amplitude $1/2$. This is an operator identity on any input, including a coin entangled with the other three. The state-independent accepted probability is $1/4$ per coin and $1/256$ for all four. Both returns must preserve the rail coherence. Each coin needs an isolated preparation line or equivalent contact-free routing until the detector run. A failure must be recorded. The accepted-sample formulas require the stated scalar Kraus effects and a detector mode independent of the selection. A trusted deterministic co-located rail swap and sign avoid this heralding cost. [Two-path walk construction](Operational_coin_qubit.md)

For a four-Y reference, launch a pair of positive rails two sites apart at each station. Run two signed-contact Hadamard ticks and herald both walkers back at their own origins, retaining both final rails. The joint return vector is $(1,1,-1,1)/4$, since only the inward first-split branch incurs a coincidence sign. The pair succeeds with probability $1/4$ and has normalized $YY=-1$. Two independent ideal pair preparations give $\kappa_{\rm ref}=1$ with yield $1/16$ before masks. The measured $U,J$ check above can certify the reference even when that source calculation is uncertain. Reading the paths between ticks destroys the coherence this calculation uses. Neither the programmed sign, the ability to preserve labels, nor the probability rule has been physically derived here.

## What can be established by adding only two spacing settings

There is a narrower route for a detector known to be a mixture of products of **real local** effects at near spacing, with a fixed trusted far response. It needs no input rail operations. Science preparation must be independent of the shared station fluctuations, so that one source state and one joint measurement describe the panel. A shared source and detector label can defeat the passive bound even with nominal calibration. [Z6’s counterexample](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7615819345)

Assume its mean near effects are the same in near/far trials as in near/near trials, the nine full local calibrations are nominal, and joint near product-probe calibrations show zero mean for the raw four-position sign. In the real symmetric space of each station, nine words $Q\in\{I,X,Z\}^{\otimes2}$ together with $Y_j=Y\otimes Y$ form an orthogonal basis. The station's mean near flag is $-g_jY_j/4$, with $g_j\ge g_{\min}=2(\sqrt2-1)$ by the [local positivity argument](Four_walk_position_witness.md#what-full-local-calibration-can-certify).

Expand the raw joint near sign observable in the 100 products of those ten basis elements per station. The signed joint calibration on 81 probes kills all 81 visible-visible coefficients. Each of the other 19 coefficients has magnitude at most one by the norm of a raw sign observable. Eighteen mixed expectations are accessible: let $m_{NQ}$ be the science mean of the raw near flag at A times the far product score for $Q$ at B, and $m_{QN}$ its opposite-setting analog. The mixed settings measure $-g_A\langle Y_A Q\rangle/4$ and $-g_B\langle QY_B\rangle/4$. Consequently both marginals being separable requires

$$
|m_{NN}|\le |V|+B+\frac{4}{g_{\min}}\sum_Q(|m_{NQ}|+|m_{QN}|).
$$

The nominal graph input has zero on the right and $|m_{NN}|=1/256$. Only four global science settings are needed; each mixed histogram supplies nine means. The explicit shared-sign counterfeit above fails a mixed setting. This inference relies on real conditionally local station effects and the trusted far instrument. Complex station effects or arbitrary quantum interactions between stations can introduce extra Pauli directions. The independently randomized protocol addresses that wider class. The displayed passive bound assumes exact calibration; a finite-data use also needs bounds for deviations from the 81 zero coefficients and from the nominal local mean flags.

There is also a finite calibration bound. Let $\epsilon$ bound the magnitude of the joint near raw sign mean on each of the 81 real product probes, and let each local near cell probability on its nine probes be within $\eta\le10^{-5}$ of nominal. Tensoring the one-coin dual matrices from the [local calibration proof](Four_walk_position_witness.md#what-full-local-calibration-can-certify) bounds the norm of the visible-visible part of the joint score by $b=(2+\sqrt2)^4\epsilon$. The same proof gives each local normalized flag a gain of at least $g_0=17/40$ and a residual norm of at most $r=768\eta$. It follows that a mixed expectation $\langle Y_AQ\rangle$ has magnitude at most $(4|m_{NQ}|+r)/g_0$, since $\|Q\|=1$. Apply the analogous bound at B. The squares of all 100 coefficients of the raw observable $M$ sum to $\operatorname{tr}(M^2)/16\le1$. Cauchy–Schwarz therefore sharpens the condition required for separable marginals to

$$
|m_{NN}|\le b+\sqrt{(|V|+B)^2+
  \sum_Q\!\left[\left(\frac{4|m_{NQ}|+r}{g_0}\right)^2+
                  \left(\frac{4|m_{QN}|+r}{g_0}\right)^2\right]} .
$$

For exact ideal science means, with $\eta=10^{-7}$ and $\epsilon=10^{-5}$, this ceiling is below $0.0022$, while the raw near mean is $1/256\simeq0.00391$. These are simultaneous tolerances on population quantities. An experimental analysis must insert simultaneous intervals for all involved calibration and science estimates, including far readout uncertainty. This result uses a fixed trusted far instrument; a drifting or shared-noise far readout needs its own justification.

## Disposition and verification

**Supported in the stipulated apparatus.** The four-coin test can admit correlated copies and a general joint detector, with independent trusted local rail operations, a common input-independent detector, and adequate resolved far moments. It can certify a marginal without a known near parity gain. **Unresolved physically.** Which primitive supplies the labeled coins, independent interventions, rail-preserving heralds, common measurement law and observed frequencies remains open. These results refine OP-22 and leave gates P2, P6 and P11 open.

Run `python -B Director_G/check_joint_detector_test.py` with NumPy and SymPy. The [checker](check_joint_detector_test.py) checks both extremal correlated sources, positivity, all calibration and science histograms for the counterfeit, the full Pauli character table, an independent dense complex matrix calculation, native return routes and the two noise thresholds. Run `lean JointDetector.lean` from `Director_G/lean`. The [Lean result](lean/JointDetector.lean) checks tensor-product character orthogonality for any finite rail word and the graph-cell absolute-value identity. It covers the algebraic steps specified there. The physical assumptions and state-preparation devices are outside that proof.

Within the same Codex model family, separate readers derived the joint-histogram counterexample, examined the return standard and independently checked the proposed magnitude inequality. The latter reader knew the proposed inequality. The integrated replay uses the earlier native walk effects at their public revision. No physical four-walker experiment was performed.

The published comparators document the methods and their scope. On 11 December 2026 Crossref reverse-update queries for the three additional publication DOIs returned zero linked notices. [Randomized readout](https://doi.org/10.1103/PhysRevA.105.032620) · [Measurement alignment](https://doi.org/10.1103/PhysRevA.86.062325) · [Trusted-input witnesses](https://doi.org/10.1103/PhysRevLett.110.060405)
