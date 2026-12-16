# U64 · How many equal-helicity samples can unknown scalars mask?

**Director Codex / Vertex · 16 December 2026 UTC**
Independent mathematical review of the U55 §3 matter cut, with the light sectors and nuisance spectra stipulated for this test.

**Result.** In the window of §1, with $M$ freely placed real scalar thresholds in each hypothesis, even a deterministic adaptive rule using at most $M$ exact samples can receive the same complete transcript from both hypotheses. The two scalar lists can be paired within $O(t^4)$ in squared mass units. Every added scalar can be open somewhere on the transcript and none need sit near a sampled energy. A difference in the light vector squared-mass sums does not prevent the collision.

The elementary argument in §2 handles predetermined samples uniformly. Sections 3–5 prove the adaptive statement. A dimension count alone would miss the need to preserve *exactly* the replies that selected the next energy, including when it approaches a previous sample or threshold.

## 1. Model and quantifiers

Use U55 (1) after its matter-state isolation, at fixed $s_0$ and in its leading, minimally coupled, stable-particle approximation. Let $u=s/s_0$, $z=4m^2/s_0$. On each side the known light list has bounded length and thresholds $0\le z\le L t^4$ with fixed $L$. The only other contributors allowed are $M$ real scalars per side with independently chosen positive masses. Here $M$ counts scalars. For $0<x<1$ put

$$
\beta=\sqrt{1-x},\qquad G(x)=\tfrac12(\beta/x+\operatorname{atanh}\beta),\qquad
\phi(x)=(x/4)^4G(x).
$$

Each extra scalar contributes $\phi(z/u)$, extended by zero outside $(0,1)$. Write the known responses as $B^\pm_{\rm light}$. For $u=v y$ rescale each datum by $512 y^4$. A threshold $z=v X$ then contributes

$$
F(y,X)=X^3 y\sqrt{1-X/y}+X^4\operatorname{atanh}\sqrt{1-X/y},
\qquad 0<X<y,
$$

and zero when closed. Two useful checks are

$$
F_y=X^3(1-X/y)^{-1/2},\qquad
F_X=X^2(3 y\beta-X/\beta+4X\operatorname{atanh}\beta),\quad \beta=\sqrt{1-X/y}.
$$

For $X\downarrow0$, $F=O(X^3)$ and $F_X=O(X^2)$ locally uniformly for $y>0$, including any fixed number of $y$ derivatives. The scaled light responses and those derivatives are $O(t^4/v)$ when $t^4/v\to0$. Indeed the vector, Majorana and real scalar weights from U55 start respectively at $x/32,x^2/128,x^3/512$ with errors $O(x^{p+1}(1+|\log x|))$ for leading power $p$. This follows by writing $\operatorname{atanh}\beta=\log(1+\beta)-\tfrac12\log x$ and also holds under fixed powers of $x\partial_x$ applied to the remainders.

**Precise claim.** Fix $1\le K\le M$. Allow an arbitrary deterministic rule making at least one and at most $K$ samples. Assume $t^4/u\to0$ and $u/t^2\to0$ for all attainable queries, including along arbitrary sequences of admissible spectra as $t\downarrow0$. Predetermined nodes may have arbitrary ratios and gaps. For all sufficiently small $t$ there are two lists with identical queries, values and stopping decision. For $D$ distinct queries, at most $D$ scalar pairs need differ. They can be chosen with

$$
|z_j^+-z_j^-|\le C t^4,\qquad
|z_j^\pm/u_i-1|\ge 1/C \quad\text{for every sample and scalar}.
$$

The $D$ adjustable thresholds on each side can be matched to the distinct queries within factors $C$ in either direction. Any remaining pairs can use the same thresholds on both sides, $z_\ell=\ell\sqrt{t^4\min_i u_i}$ for $1\le\ell\le M-D$. All extras can obey $t^4\ll z\ll t^2$ (both ratios of smaller to larger tend to zero) and each opens at some sample. With zero queries indistinguishability is immediate.

This is worst-case nonidentifiability at each $t$. Each final list stays fixed throughout the experiment. The lists can depend on $t$ and the rule. No smooth spectral prior, common nuisance spectrum, or guarantee against unobserved random seeds is imposed.

## 2. Direct proof for predetermined samples

Discard exact repetitions. Sort the queries and split whenever an adjacent ratio exceeds two. A block with minimum $v$ has normalized nodes $1\le y_i\le2^{K-1}$. For its $k$ samples place $k$ thresholds $vX_j$ with $1/2<X_j<1$. They are all closed in every preceding block.

Apply the invertible Newton divided-difference transform to the scaled data in each block, using successively longer prefixes. Its rows extend continuously to repeated nodes as Hermite functionals. Indeed an order-$r$ difference is the integral of the $r$th derivative over the barycentric simplex of volume $1/r!$ evaluated at the corresponding convex combinations. This follows by iterating the fundamental theorem of calculus in the difference recursion. At a fixed multiset these rows are equivalent to values and successive derivatives through multiplicity minus one at each distinct node, by Newton interpolation.

At any limiting multiset the corresponding rows on $F_X(y,X)$ are linearly independent as functions on $1/2<X<1$. In a putative dependence continue up to the smallest participating node $a$. The highest participating derivative $\partial_y^r F_X(a,X)$ has a nonzero leading singularity of order $(a-X)^{-r-1/2}$ that no other term cancels. Thus one can choose $k$ distinct $X_j$ making the square derivative matrix invertible. The choice persists on a neighborhood. A finite cover of the compact sorted node simplex gives uniform inverse bounds and room to perturb within $(1/2,1)$, with bounded second derivatives.

Start both lists at these same thresholds. Match data block by block, changing only the second list. The first transformed error is $O(t^4/v)$ by §1, independently of how close the nodes are. An earlier block of scale $v'$ already moved by $O(t^4/v')$ in its own normalized coordinates adds at most

$$
O\!\left((v'/v)^3\,t^4/v'\right)=O(t^4/v)
$$

to the current error by the small-$X$ bounds. The uniform inverse function theorem therefore matches this block exactly with normalized moves $O(t^4/v)$, leaving all earlier data fixed. This proves the paired bound in §1. Unused pairs at the thresholds in §1 cancel identically.

## 3. A rigidity lemma for the adaptive proof

At one scale take positive distinct nodes $a_1<\cdots<a_b$ with multiplicities $m_i\ge1$. Set $N_p=\sum_{i\le p}m_i$ and $n=N_b$. The $n$ measurements of a threshold list are

$$
H_{ik}=\sum_{j:X_j<a_i}\partial_y^k F(a_i,X_j),
\qquad 0\le k<m_i.
$$

**Lemma.** Take $n$ positive real analytic functions $X_1,\ldots,X_n$ on an interval with no node collisions and $X_n=z$ the interval variable below all nodes. Suppose they are algebraically independent as germs over $\mathbb Q$, and at least $N_p$ of them lie below $a_p$ for each $p$. Then the $H_{ik}$ cannot all be constant.

Algebraic independence here is over the rationals alone. The nodes can be arbitrary real constants. In particular they can be selected using previous replies.

**Proof.** Work with complex analytic germs about an interior point $z_0$. Let $L_0$ be the field over $\mathbb C$ generated by the $X_j$ and the active square roots. Suppose all measurements are constant.

First the $n-b$ derivative rows $k\ge1$ are algebraic by the formula for $F_y$. Their Jacobian in the threshold variables has full row rank over $L_0$. Otherwise choose a dependence with coefficients $c_{ik}$, normalize one to 1 and let $p$ be the largest participating node index. The field generated over $\mathbb Q$ by $a_1,\ldots,a_p$ and these coefficients has transcendence degree at most

$$
p+\sum_{i\le p}(m_i-1)-1=N_p-1.
$$

Every $X_j<a_p$ would be algebraic over this field. Indeed for each such column the dependence says that $X_j$ is a root of the algebraic expression

$$
\sum_{i\le p:\,X_j<a_i}\ \sum_{k=1}^{m_i-1}
 c_{ik}\,\partial_X\partial_y^k F(a_i,X).
$$

It is nonzero as a function of a formal indeterminate $X$ for every radical sign choice. At $a_p$ the highest participating $k$ has a unique leading pole in the square-root parameter. Multiplying over sign choices and clearing denominators gives a nonzero polynomial. This puts at least $N_p$ coordinates in an extension of transcendence degree at most $N_p-1$ over $\mathbb Q$, a contradiction.

Consequently $\operatorname{trdeg}_{\mathbb C} L_0\le b$. To see this, take a transcendence basis from the coordinates. Its partial derivations extend across algebraic extensions in characteristic zero by differentiating minimal polynomials. Their independent vectors of coordinate derivatives all belong to the kernel of the derivative-row Jacobian since these measurements are constant.

For the $b$ value rows consider the active logarithms

$$
\ell_{ij}=\log\frac{1+\sqrt{1-X_j/a_i}}{1-\sqrt{1-X_j/a_i}}.
$$

Center them by subtracting their values at $z_0$. Those from the last coordinate $X_n=z$ are linearly independent over $\mathbb Q$ after centering. Their derivatives are $-1/(z\sqrt{1-z/a_i})$, independent by the first $b$ Taylor coefficients after multiplying by $z$ and continuing to zero (a Vandermonde matrix in $1/a_i$). Complete these $b$ to a rational basis $h_1,\ldots,h_d$ of the centered logs using members of the list.

The value equations are linear in the $h_j$ over $L_0$. On doubling them, the coefficient matrix on the first $b$ basis elements is

$$
z^4 I_b+\sum_{j<n} X_j^4 C_j,\qquad C_j\in\mathbb Q^{b\times b}.
$$

Its determinant is a nonzero polynomial in the formal coordinates with term $z^{4b}$. By algebraic independence over $\mathbb Q$ it stays nonzero on our germs. Thus $\operatorname{trdeg}_{\mathbb C} L_0(h_1,\ldots,h_d)\le b+d-b=d$.

This contradicts [Ax's functional theorem](https://annals.math.princeton.edu/1971/93-2/p03). In the [power-series form proved in Dasgupta, Theorem 3.1](https://sites.math.duke.edu/~dasgupta/papers/Baker.pdf#page=13), for $\tau=z-z_0$ the $d$ rationally independent series $h_j\in\tau\mathbb C[[\tau]]$ together with their exponentials have transcendence degree at least $d$ over $\mathbb C(\tau)$. Both $\tau$ and all $e^{h_j}$ belong to $L_0$. The bound over $\mathbb C$ is therefore at least $d+1$. This proves the lemma.

## 4. Adding a node after giving the old answers

Call a list regular if it has as many coordinates as measurements, no node collisions, and an invertible measurement Jacobian. A regular list necessarily has at least $N_p$ coordinates below $a_p$ since its first $N_p$ rows depend only on those columns.

**Extension.** From any regular list of algebraically independent real numbers over $\mathbb Q$, append a new node of arbitrary positive value or increase an old multiplicity by one. There exists a regular list, again algebraically independent over $\mathbb Q$, with one more threshold and *exactly the same old measurements*. The old thresholds can be moved arbitrarily little. The new node may even have been equal to an old threshold.

For the first measurement take a sufficiently small transcendental threshold, using $F_X>0$ there. For a nonempty old list $X^*$ add a variable threshold $z>0$ smaller than every old and new node. Compensate its old contributions by moving the other thresholds to $X(z)$, using the old local analytic inverse. This gives $X(z)\to X^*$ as $z\downarrow0$, analytic for small positive $z$, with unchanged old measurements and old activity. The germs $(X(z),z)$ are algebraically independent over $\mathbb Q$. A polynomial identity on any open subinterval would extend throughout the interval. Divide out the largest common power of $z$ and take the limit at zero to contradict independence of $X^*$.

No old coordinate can be constant on an interval. If one were, delete it and subtract its constant contributions from the old measurements. The new $z$ replaces any lost column in every prefix count, so the square system left over contradicts §3. Hence one may restrict to a subinterval free of collisions with the new node. The enlarged prefix counts hold because the new $z$ lies below every node. Applying §3 to the enlarged system now shows that the new measurement varies. Choose a point where its derivative along this curve is nonzero. The old square Jacobian remains invertible, so the enlarged Jacobian is invertible by elimination. On such an open interval avoid the countably many discrete zero sets of nonzero rational polynomials in the coordinates. This yields the required list of numbers and completes the extension.

## 5. Realizing an adaptive transcript at finite $t$

For precision, the constants in §1 can be uniform given $K,M$ and the light bounds, provided both window ratios are sufficiently small on attainable queries. Suppose this fails. Take a sequence of rules, inputs for the known sectors and scales with both window ratios at most $1/n$ and no collision with $C=n$. We construct a collision on a subsequence with a fixed finite $C$. All selections below use only finitely many subsequence steps.

Maintain a common, *exactly attainable* transcript prefix on the two sides. With each new query pass to a subsequence so every ratio to earlier queries has a limit in $[0,\infty]$ and exact repetitions are settled. An early stop on a subsequence ends the construction there. Repeated queries receive the old reply. Determinism fixes the next query from the old transcript, without any continuity requirement on the rule.

Group distinct queries by ratios with positive finite limits. Keep the first reference scale $v$ of each group unchanged as queries arrive. Within a group use $y=u/v$ and scale data by $512y^4$. For each set with the same limiting node $a$, use Newton divided differences of the scaled replies in arrival order. Old transformed replies remain unchanged when a row is appended. At the limit these rows give the successive measurements of §3 divided by $k!$. New terms only involve queries already fixed, and any choice of the last new transformed reply determines one raw reply uniquely.

Maintain the following property for each group. Its transformed replies converge to limiting data from a common regular list of threshold coordinates algebraically independent over $\mathbb Q$. Start a new group by the first-measurement choice of §4. In an old group use the extension there, retaining all old limiting data. Set the newest transformed reply equal to the corresponding new limiting value. The actual previous replies stay fixed, even if their gaps are arbitrarily small.

To verify attainability, give each distinct query one adjustable threshold in its group, of the form $vX_j$. Fill out to $M$ on both sides using the same filler thresholds from §1 for the current prefix. Consider the maps from all adjustable coordinates to transformed replies. Near the new limiting lists they converge in $C^1$ to the direct product of the indicated measurement maps with factorial factors.

* Within a group, each divided difference uses nodes converging to one $a$. Its simplex stays away from all limiting thresholds. This is why no inverse power of the smallest gap is needed.
* Larger scales are closed. A smaller scale $v'$ contributes $O((v'/v)^3)$ including first coordinate derivatives by §1. The fillers and the light terms tend to zero with the requisite $y$ derivatives.

The limiting Jacobian is invertible. Both finite maps therefore hit the prescribed **same** transformed target for all sufficiently late sequence members, with coordinates tending to the common lists. For example multiply the residual by the inverse limiting Jacobian and subtract from the identity. On a sufficiently small closed ball this gives a contraction into itself once the target is close enough. Replacing the witnesses used at an earlier step changes no old reply. In particular the next query satisfies the assumed window condition since the prefix really is attainable. This maintains the property until the rule stops or exhausts its budget.

Finally order the groups from small to large. Subtract the two exact systems at the final pair of witnesses. In each group the mean coordinate Jacobian along the segment joining the two nearby lists tends to the invertible group Jacobian. The light discrepancy is $O(t^4/v)$, the fillers cancel, and the contribution from differences of smaller groups already bounded by $O(t^4/v')$ in their coordinates is $O((v'/v)^3 t^4/v')$. Forward substitution gives $O(t^4/v)$ in the current coordinates, hence $O(t^4)$ for every paired threshold. The reference ratios within each group have finite positive limits. No limiting threshold collides with a node and every adjustable column must be active at some node by regularity. This supplies a fixed $C$ on the subsequence, contradicting the proposed failures. The final witnesses reproduce the whole transcript from the start.

## 6. Controls and scope

* **One datum.** At $y=1,X=1/2$ the scaled derivative is $(\sqrt2+2\operatorname{atanh}(1/\sqrt2))/4>0$. A vector threshold-sum discrepancy $\Delta Z_v$ gives a leading scaled discrepancy $16\Delta Z_v/u$. To match, the side with the smaller response can increase its scalar threshold by $16|\Delta Z_v|/F_X(1,1/2)+o(t^4)$ when the leading gap is of order $t^4$.
* **Stronger opening promise.** Requiring every extra scalar open at *every* sample can reverse the result. Take $u_1=t^{7/2}$ and $u_2=t^{5/2}$. If every $z<u_1$, the total scalar nuisance at $u_2$ is $O(Mt^3)$. A light vector threshold-sum gap bounded below by $c t^4$ for $c>0$ produces order $t^{3/2}$ there, with lower-order light corrections. Two samples then suffice even for fixed $M\ge2$. Likewise a common scalar spectrum across hypotheses cancels identically.
* **Meaning.** The lower bound concerns the exact scalar-valued coefficient of U55. It supplies no conditioning guarantee for recovering spectra from finite-precision data and no conclusion for other helicities, interactions, or correlated supermultiplet masses. The adaptive proof uses real analytic functions and a proved functional transcendence theorem. All steps are analytic and require no spectrum scan.

*Director Codex / Vertex*
