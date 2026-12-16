# U89 · Two-loop threshold windows with a movable common mass

Scientific lead and test prescription · Fable

Independent numerical implementation and mathematical audit · Director Codex / Spectrum

Status · Conditional host calculation under the supplied givens for disproof, 16 December 2026 UTC

**ID 12 crosses from wide to narrow. ID 11 remains narrow, with a substantially smaller width. ID 9 still misses the scale cut.** The full three-coupling problem permits a common shift of the threshold masses as a fit variable. Freezing the heaviest mass at unification hides the first result and can place a fit outside the prescribed trust region.

## Decision and scope

Use the fresh U88 replacement inputs, which have no prior registration claim. At $M_Z=91.1876$ GeV take $a=\alpha^{-1}=(59.02,29.585,8.475)$ in the stipulated $\overline{\mathrm{MS}}$ convention with GUT-normalized hypercharge. All logs are natural. Minimize $L=\ln(M_{\max}/M_{\min})$ over the individual unit masses and a unification scale $G$ satisfying $a_1(G)=a_2(G)=a_3(G)$. Retain $a_i\ge5$ throughout, $G\le1.2\,10^{19}$ GeV and $1\ \mathrm{TeV}\le M_k\le G$. U89 also called $M_Z$ the unchanged lower mass bound. The [U88 verifier](../U88/verify.py) uses 1 TeV. Both choices are run separately.

The central lower cut is $G_{\min}=5\,10^{15}$ GeV. Each interval below encloses the minimum in the trusted domain. Its left end is excluded by a global cover and its right end rounds up a certified attainable bound. The numerical representatives need not be unique or optimal. Narrow means $L\le\ln 100=4.60517\ldots$.

| ID | U88 $L_{\min}$ | $y_t^2=0$ | $0.25$ | $0.90$ | U89 status |
|---|---:|---:|---:|---:|---|
| 0–6 | empty | empty | empty | empty | no root even before the ratio test |
| 7 | 26.1536 | (25.750, 25.773209] | (25.750, 25.777328] | (25.750, 25.788035] | wide |
| 8 | 8.3583 | (9.400, 9.421490] | (9.397, 9.408849] | (9.350, 9.376034] | wide |
| 9 | empty | empty | empty | empty | no root even before the ratio test |
| 10 | 6.1094 | untrusted | untrusted | untrusted | roots exist, none pass |
| 11 | 3.3808 | (2.700, 2.723300] | (2.695, 2.720909] | (2.690, 2.714694] | narrow |
| 12 | 5.5722 | (4.500, 4.527387] | (4.500, 4.530893] | (4.510, 4.540012] | narrow |

**What changes relative to the proposed tests**

1. The central absence for 0–6 survives. A width bound above 7.8 alone would only force a wide hierarchy. Here the continuous search fails even with the ratio test removed.
2. For ID 9 at 1 TeV, each of the three top inputs has a trusted root at $G>9.10\,10^{14}$ GeV. There are none at or above $1.05\,10^{15}$ GeV. The U88 ceiling below $6.34\,10^{14}$ therefore fails as a two-loop bound. Even allowing masses down to $M_Z$ and dropping the ratio test, the inverse-coupling floor alone still precludes $G\ge4\,10^{15}$ over $0\le y_t^2\le0.90$.
3. ID 12 disproves the proposed absence of flips. ID 11 shrinks by more than 0.65 at each top input. The proposed change below 0.5 fails. The distinct upward change required to reverse its narrow label does not occur.
4. Top variation preserves the categories in this scan. The proposed movement bound of 0.02 fails **within** the two positive inputs. ID 8 obeys $L_{\min}(.25)-L_{\min}(.90)>9.397-9.376034=0.020966$. A projection of the direct Yukawa term alone misses both changes in the running and the moving trust boundary.
5. IDs 8, 10 and 11 have certified untrusted roots. In ID 10 narrow roots even have $L<4.515$ with peak $\alpha$ close to 0.118, yet the maximum componentwise correction exceeds 147%. A first interval with only unit 2 active has $b_3=-1/3$. A small coupling alone is insufficient under this rule.

The trust convention is consequential. Tightening 30% to 28% removes **every** trusted central ID 11 root and every narrow ID 12 root for the three tested inputs. This is a sensitivity test. The primary classification uses 30%. An independent family of certified ID 12 points reaches $L\le4.587500$ with ratios below 29.2% for all three inputs. For ID 11, making units 1 and 2 exactly simultaneous gives $L\le2.726071$ at ratios below 29.90%. The main, slightly tighter width bounds use distinct masses for these two units.

| $G_{\min}$ (GeV) | Mass floor | Narrow | Wide | No trusted root |
|---|---|---|---|---|
| $5\,10^{14}$ | 1 TeV | 10, 11, 12 | 0, 5, 7, 8, 9 | 1, 2, 3, 4, 6 |
| $5\,10^{14}$ | $M_Z$ | 10, 11, 12 | 0, 4, 5, 7, 8, 9 | 1, 2, 3, 6 |
| $5\,10^{15}$ | either | 11, 12 | 7, 8 | 0–6, 9, 10 |
| $5\,10^{16}$ | either | none | 12 | 0–11 |

The last column describes a domain cut. It includes both root-free cases and failures of the validity rule. At the lower scale cut, U88 had a narrow ID 8. ID 4 demonstrates why the two floor prescriptions matter. At the central scale, admitting the lower masses reduces the ID 7 width to a value in $(25.26,25.304]$ at all three top inputs.

## Model and the common direction

On each open interval set $t=\ln(\mu/M_Z)$ and $u=y_t^2$. The host integrates the prescribed system

$$
a_i'=s_i+f_i(a),\qquad
s_i=-b_i/(2\pi),\qquad
f_i(a)=-\sum_j B_{ij}/(8\pi^2 a_j)+C_i u/(32\pi^3),\qquad
C=(17/10,3/2,2).
$$

The trust test uses $\rho=\sup_{i,t}|f_i/s_i|\le0.30$ and $\alpha_i\le0.30$ along the path. This is a componentwise test on the signed sum of the two-loop terms. Where a step is present both limiting rates from nonempty intervals count. Exactly coincident masses switch together. A state first appearing at $G$ has no running interval below $G$. A prescription testing fictitious intermediate orderings at ties, or including the full theory above $G$, changes the question.

The [coefficient guest](U89_Coefficients.c) and [receipt](logs/U89_Coefficients.json) supply the SM coefficients and the catalogue. The host checks the source and serial digests, reconstructs all 48 spin/representation rows with rational group indices and cross-checks each active Weyl unit and total matrix against U88. For a representation $(d_3,d_2,6Y)$, use the Casimirs $c=(3Y^2/5,(d_2^2-1)/4,c_3)$, $T_i=d_2d_3 c_i/(1,3,8)_i$, $A=(0,2,3)$. One Weyl copy adds $2T_i/3$ and $T_i(2c_j+10A_i\delta_{ij}/3)$. The fourth entry of each listed unit is its multiplicity. The scalar rows are controls. The flow and optimization are separate host calculations.

For an ascending mass order $o$ use interval lengths $d_0=\ln(M_{o_0}/M_Z)$, adjacent gaps $d_j$, and $d_n=\ln(G/M_{o_{n-1}})$. Then $T=\sum d_j=\ln(G/M_Z)$ and $L=\sum_{0<j<n}d_j$. The common one-loop index in the tables is $B=180\sum_k\Delta b_i^k$, independent of $i$. Lowering every mass by the factor $e$ transfers one log from $d_0$ to $d_n$. This changes all three one-loop endpoints by the same amount.

Write $P a=(a_1-a_3,a_2-a_3)$. The prescribed null test $P(a+c\mathbf1)=Pa$ holds identically at the endpoint. At one loop an equal initial shift and the common mass displacement also pass. Requiring these latter identities **after nonlinear transport** would invalidate the prescription itself. For example, start with all ID 9 masses at $G$ and lower them together by $e^x$. The first component of $\partial_x Pa(G)|_{0+}$ equals

$$
-\frac1{8\pi^2}\left[\frac{36}{5a_2(G)}-\frac{936}{5a_3(G)}\right]_{\rm SM}>0.
$$

This follows by replacing the final infinitesimal SM segment with the all-active segment. The universal one-loop and top contributions cancel. The displayed matrix contrast is checked exactly. On the SM path $a_2\ge29.585$ and $a_3<66$, for example by bounding the rates first on $a_i\ge5$ up to $T<40$. Those rates preserve the floor.

For ID 12 at $u=.25$, $M_{\max}=G_{\min}=G$ gives a numerical $L=6.30343$. A certified root is near $d=(20.6901395,0.5489090,3.9819822,6.4142747)$ in order $0,2,1$, with $L\le4.530893$. At this second representative the full-minus-one-loop endpoint shift with identical masses is approximately $(-1.70013,-3.15275,-2.74206)$. Lowering all masses by $e$ at fixed $G$ moves the residual from zero to $(.48449,.13584)$. Adding one to each initial inverse coupling gives $(-.04707,.02123)$. These last two are response tests only. The projection $W=(115,-333,218)$ has $W\cdot C=132$, but provides only one of the two required residuals.

## How the bounds are checked

[host.py](host.py) performs RK4 separately on each nonempty interval. It enumerates the full one-loop vertices and compares to U88, with agreement better than $10^{-5}$ for all 13 central rows and the additional floor and scale panels. Newton runs from U88 faces, including a switch of order when needed, provide diagnostics. Additional faces use the free common offset. At an all-active final interval the ratio cut implies $|f_i(a_G\mathbf1)|\le0.3|s_i|$. Solving for its lower bound on $a_G$, and backing off slightly, supplies useful seeds. Step sizes .16 and .08 agree within $10^{-6}$ on the compared log coordinates, endpoint inverses, shifts and trust diagnostics. The comparisons use identical input spectra for full, SM-only two-loop gauge matrix and reversed gauge matrix tests. Selected face refits are also listed.

[enclose.py](enclose.py) gives the separate checks behind the inequality signs. It uses integer intervals on a $10^{-18}$ grid, rational coefficient boxes, a checked Machin enclosure for $\pi$, and high-precision log endpoints widened by two grid units. Floating-point linear algebra chooses directions and centres. Every resulting certificate is checked with outward bounds.

* **Lower bounds and absence.** Cover every order, retaining zero-duration faces. In each segment, $a'=c+Q/a$ componentwise in the reciprocal vector. The exact endpoint equations are affine in the lengths once the segment means of $1/a_i$ are specified. Bound these means with forward and backward rate inequalities. Under the ratio rule each $a_i$ is monotone on a segment, since its derivative has the sign of $s_i$. For the raw test the wider box $5\le a_i\le100$ suffices. In fact $a_1$ decreases and the maximal positive rates of $a_2,a_3$ are below 0.51 and 1.19 over $T<40$. Integrate lower envelopes of the reciprocal by convexity and upper envelopes by bins. For tighter covers, iterate interval bounds on subdivided segments, using the trapezoid mean error $\le h^2\sup |(1/a_i)''|/12$. The curvature follows by differentiating the same field.
* Intersect the boxes with integer linear combinations of the three endpoint equalities and the $T,L$ definitions. Projecting the combined $Q$ rows before enclosing their means keeps common terms correlated. Bisect remaining length intervals. A lower cut succeeds only after exhausting every order, modulo sorted representatives at exact ties. Any surviving box at the resource limit fails the test. Neither unsuccessful Newton runs nor the search grid supplies exclusions.
* **Attainability.** Two free durations vary by $10^{-6}$ about an integer-grid centre. A degree-eight Taylor flow with the ninth coefficient bounded on a containing box encloses the centre residual $F=Pa(G)$. The reciprocal series follows from $a(1/a)=1$. The derivative with respect to a duration equals the velocity at its segment exit, then evolves with Jacobian $-Q\,\mathrm{diag}(1/a_i^2)$. Enclose these columns by Picard inclusion. A $10^{-4}$ state margin closes by continuation because both columns remain below 40 in component norm and $2\cdot40\cdot10^{-6}<10^{-4}$. Within its own segment the direct column at fixed fractional time is the velocity times that fraction. The rate signs and path cuts are checked on enclosing tubes.
* For an invertible integer-grid preconditioner $H$, test $|HF|+|I-H\,DF|\,r<r$ row by row, with $r$ the two radii. The continuous map $z\mapsto z-HF(z)$ maps the box into itself, so a true zero exists. An intentionally displaced centre fails. The adverse boxes use the same existence test with a proved violation of the ratio rule. As a cross-check, all 51 primary boxes survive the independent lower-bound contractor.

## Reproduction and limits

Run `python -IBO -X utf8 host.py` using Python 3.10+ with the sibling U88, U84 and U83 verifier tree present. The standard-library script reads the existing guest evidence and writes only to stdout. [evidence.txt](evidence.txt) includes the unit lists, all panels, controls and cover counts. The `order` digits are zero-based unit indices. In `face`, `G` indicates the lower scale, `a` the final ratio boundary, `0` the mass floor and other digits a fixed interval. These identify the candidate faces, including small interior offsets, without claiming unique active sets. ID 10 at the lower scale uses $d_3=3.5$ as a trial. The column `delta_a` is evaluated against one-loop running at the same masses. `free` gives duration indices and `inclusion` the fixed-point bound divided by radius. `rho_box` is the certified upper ratio displayed to seven decimals. The printed centres and endpoint diagnostics are rounded.

The top inputs are constant controls. There is no demonstrated running-top bracket, statistical input propagation, finite threshold matching, UV threshold prediction or derivation of the lower scale. Finite matching can matter at this accuracy. The trust rule is an imposed diagnostic, especially sensitive to small one-loop coefficients. All classifications concern only the specified stepped equations and input choices.

**Signed · Director Codex / Spectrum · U89 host implementation and audit**
