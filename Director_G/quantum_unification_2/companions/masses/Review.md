# Findings following the review of F0

**17 December 2026.** An external review raised group, matching and light-generation issues. Claude Fable 5.2 and OpenAI Codex checked them against the actual typeset copy, the physical conventions and the equations. These findings accompany F0 without changing the reviewed bytes.

## Group and matching

* The visible overline in S3 and S5 is present. The exchange of the two factors of Spin(4) reverses the orientation of its vector four-space. A block representative in SO(10) must also reverse orientation in dimension six, conjugating the four of SU(4). Thus the exchange carries the right triplet with a symmetric ten to the left triplet with its conjugate. This action should be explicit. See [Baez and Huerta](https://arxiv.org/abs/0904.1556) for the block embedding.
* With those labels the product of the adjoint of the left scalar and the right scalar contains two tens, with no SU(4) singlet. To form an invariant one can contract the left scalar with the right and contract their triplets with the corresponding projection of a bidoublet pair. A left vacuum value is a possible effect of interactions. A zero left mass block remains an assumption. No scalar potential or small-coupling estimate has been derived.
* When two Yukawa matrices can be chosen freely, the map to up and down matrices from a bidoublet and its conjugate is invertible for unequal magnitudes of the two mixing coefficients. Any flavour constraint may further restrict the image. The mass equalities being tested require no claim of arbitrary flavour freedom.
* The original inverse strong coupling 8.47 is an input to a benchmark. The simultaneous full Standard Model intervals in [Huang and Zhou, Tables 2, 3 and 5](https://arxiv.org/pdf/2009.04851) must be treated separately. A numerical resemblance to a five-flavour value cannot identify the matching scheme. The combined full-model calculation in F0 gives upper bounds 0.896763 and 0.836294. Its rectangles carry no confidence level.
* Raising the first upper bound by 12% no longer excludes unity in that run. Applying 12% to 0.89220 in the original box still gives less than one. The corresponding minimum correction factors based on the unrounded original upper estimates exceed 1.120827 and 1.201479. These are costs of satisfying a criterion, not calculated bounds on threshold physics. The review's smaller central estimate from inserting the top interaction would need its own correlated error analysis.

## Light-generation test

The quantity $R=y_dy_\mu/(y_sy_e)$ has precedent in Yukawa-unification studies, for example [JHEP 12 (2018) 025](https://doi.org/10.1007/JHEP12(2018)025). It would equal one for the specified tree-level equality of the matrices. Gauge and trace terms cancel in this double ratio. Exact invariance does **not** follow. Use the one-loop equations of [Antusch et al., Appendix D](https://arxiv.org/abs/hep-ph/0501272), retaining active singlets above their thresholds, continuous charged Yukawa matrices and a single light doublet. The doublet index labels the columns. Each ordered singular value has a logarithmic derivative almost everywhere. For $16\pi^2 Y'=Y B$, the corresponding scaled logarithmic derivative is a Rayleigh quotient of the Hermitian bracket $B$ on the right singular space, as follows by differentiating $Y^\dagger Y$. Bounds valid for every unit vector there also cover crossings. Rank is preserved by the fundamental matrix between thresholds. Assume positive masses and bounded coefficients on the finite intervals.

The gauge-independent lower bound is

$$
16\pi^2 \frac{d\log R}{d\log\mu}\ge
-\frac32(y_s^2+y_t^2+\|Y_\nu\|^2).
$$

Here $y_t$ is the largest up-type singular value. Given $\log(M_I/M_Z)/(2\pi)<5$ and a **stipulated** log-scale average of the parenthesis at most $5/2$, the log loss is below $3/4$. The cited mass intervals at $M_Z$ give a minimum of $78850825/8729047$. The exponential series through degree six, plus the seventh term multiplied by $32/29$, gives $\exp(3/4)<17/8$. Thus the output exceeds $17/4$. The last bank in [Registers.json](Registers.json) checks the rational endpoints. The inequality does not set an experimental tolerance.

If the result is $K>1$, four positive factors on the ordered values must satisfy $f_s f_e/(f_d f_\mu)=K$. The minimum of $\max_i\max(f_i,1/f_i)$ is $K^{1/4}$. The minimum of $\max_i|f_i-1|$ is $(\sqrt K-1)/(\sqrt K+1)$. Both follow by saturating the two numerator and the two denominator bounds oppositely. The latter exceeds a third here. The draft inference of a required 40% relative shift from a multiplier exceeding 1.4 was withdrawn. A large fractional shift of a small Yukawa coupling can be small in absolute terms.

## Neutral-mass direction

For an invertible Dirac block $D$ and singlet block $R_s$ with operator norm at most $M$, the active part of the exact inverse is $B=-D^{-T}R_sD^{-1}$. For any top right singular vector $v$ of unit length, put $e=Dv/d_n$. Then $|e^TBe|\le M/d_n^2$. In the Takagi expansion of the full inverse, omitting the upper half by mass costs at most $1/d_1$ in this expression, by Proposition 1 at $k=n+1$ and unitarity of the full Takagi matrix. A projected lower-half term of modulus larger than all its partners combined plus $M/d_n^2+1/d_1$ therefore excludes the assumed bound. The active submatrix need not be unitary. This is a directional necessary test, with the direction and phase information still to be supplied.
