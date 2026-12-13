# Three real elementary arms with fluctuating intensities

**G6 candidate ontology — givens and stipulations, partial v0.1.** This is a proposed calibration of three elementary signed contributions. The mean-output test presumes one common ensemble for all settings. For the numerical comparisons below, the normalized second moment is $G=3q$.


On each launch take three real signed arm amplitudes, each in one definite class. Add amplitudes in the same class and add powers across classes. Let \(D\) be the resulting dark-port power on that launch, \(I_i\) the three individual arm powers, \(S=\sum I_i\) and \(Q=\sum I_i^2\). The same preparation ensemble must underlie the isolated-arm and combined measurements. The detector gains and the relation between its output and these powers are experimental inputs.

## Arbitrary power fluctuations

Set \(M=E S>0\), \(q=E Q/M^2\). Always \(q\ge1/3\). Write \(h=\sqrt{(3q-1)/2}\). The exact minimum of \(E D/M\) given \(M,q\) is

\[
\begin{cases}
(2\sqrt{1-h}-\sqrt{1+2h})^2/3,&1/3\le q\le1/2,\\
0,&q\ge1/2 .
\end{cases}
\]

Equal arm means \(E I_i=M/3\) give \(q-1/3=\sum_i\operatorname{Var}(I_i)/M^2\). Exact darkness requires an RMS fractional fluctuation of at least \(1/\sqrt 2\). The threshold is attained by random permutations of the real signed triple \((a,a,-2a)\). A complex trine has equal constant powers and a zero amplitude sum. Composite real vectors directed at angles \(120^\circ\) can also give that outcome. The test concerns single real elementary contributions per arm.

## Fixed power and pointwise geometry

Normalize a launch to \(S=1\), and put \(V=Q-1/3\in[0,2/3]\). Denote by \(F(V)\) the squared expression in the first line above using \(h=\sqrt{3V/2}\), evaluated on the entire interval \(0\le h\le1\). Then \(D\ge F(V)\) pointwise, and \(E D\ge F(E V)\) for constant total power one. The positive upper branch for \(V>1/6\) is measurable when the fixed-power condition is established.

Independently flipping the signs of the class sums makes the average squared scalar sum equal to \(D\). Some scalar sign choice therefore has \(d=(x+y+z)^2\le D\) with the same \(I_i\). For this scalar sum the exact quartic discriminant is

\[
32d(3-d)^3-(54Q-27-18d+7d^2)^2
=1728[(x-y)(x-z)(y-z)(x+y+z)]^2 .
\]

It places \(Q\) between \(1/2+d/3-7d^2/54\) plus or minus \(4\sqrt d(1-d/3)^{3/2}/(3\sqrt6)\). Since \(F(V)\le1\), only \(0\le d\le1\) matters. Parameterize the two endpoint families by \((x,y,z)=(1,1,-r)/\sqrt{r^2+2}\). Then

\[
V(r)=\frac{2(r^2-1)^2}{3(r^2+2)^2},\qquad d(r)=\frac{(r-2)^2}{r^2+2}.
\]

For \(1\le r\le2\), \(d\) decreases from \(1/3\) to zero and this family attains the lower \(Q\) endpoint. For \(r\ge2\), \(d\) increases from zero to one and it attains the upper \(Q\) endpoint. These endpoint identifications also follow by substitution or the sign of \(54Q-27-18d+7d^2\). On both intervals \(V\) increases. Therefore \(d\ge F(V)\) throughout, by inverting the lower endpoint for \(V\le1/6,\ d\le1/3\) and the upper for \(V\ge1/6,\ d\le1\). At \(V\le1/6,\ d>1/3\), the bound is immediate.

The derivative \(dF/dV=(r-2)(r^2+2)/[2r(r-1)]\) increases for \(r>1\). Its derivative has positive numerator \((r-1)^4+2(r-1)^3+6(r-1)+3\). This proves convexity and the fixed-power ensemble claim by Jensen. Random permutations of each minimizing triple saturate the bound at equal individual arm means. At \(D=0\) each class sum is zero, hence the sum of all signed amplitudes is zero and \(2Q=S^2\).

## Varying the power

Define \(J(w)=F(w^2-1/3)\) for \(1/\sqrt3\le w\le1/\sqrt2\) and extend \(J=0\) above this interval. It is nonincreasing and convex. Its derivative on the decreasing part is \((r-2)\sqrt{r^4+2}/[r(r-1)]\). The sign of its derivative with respect to \(r\) is the sign of \((r-1)^4+2(r-1)^3+2(r-1)+1>0\). The limiting derivative at \(r=2\) is zero.

Weight the launch distribution by \(S/M\), ignoring vacuum launches of zero new weight. Pointwise \(D/S\ge J(\sqrt Q/S)\). In this weighted distribution \(E_{\rm weighted}[\sqrt Q/S]=E\sqrt Q/M\le\sqrt q\). Jensen and monotonicity yield \(E D/M\ge J(\sqrt q)\). Fixed-power extremizers attain the bound for \(q\le1/2\). At any \(q\ge1/2\), use a dark triple with power \(2qM\) on a fraction \(1/(2q)\) of all launches and zero power on the rest. It has \(E Q/M^2=q\) and zero port power.

A convenient tangent at \(r=3/2\), which gives \(D/S=1/17\) and \(Q/S^2=113/289\), is

\[
6E D+\sqrt{113 E Q}\ge7M,\qquad
204M E D+289E Q\ge125M^2 .
\]

The second inequality also admits a direct polynomial certificate for arbitrary finite mixtures. The accompanying Lean file checks the marked sign reduction, pointwise quartic identities and this rational moment witness. Convexity and the sharp ensemble formula above use the separate analytic proof.

[Lean certificate](ThreeArmMoments.lean) · [Detector comparison against original acquisitions](photometry.md)
